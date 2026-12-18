from __future__ import annotations
import inspect
import sys
import types
from functools import partial
from typing import (
    Any,
    Dict,
    ForwardRef,
    Iterable,
    Mapping,
    Optional,
    Type,
    _eval_type,  # type: ignore
)

_EVAL_TYPE_HAS_TYPE_PARAMS = "type_params" in inspect.signature(_eval_type).parameters
_FORWARD_REF_IS_CLASS = (3, 10) > sys.version_info >= (3, 9, 8) or sys.version_info >= (3, 10, 1)
_MAKE_FORWARD_REF = (
    partial(ForwardRef, is_argument=False, is_class=True)
    if _FORWARD_REF_IS_CLASS else
    partial(ForwardRef, is_argument=False)
)


def _clone_pep649_annotate(
    annotate: Any,
    exclude_types: tuple[Type[Any], ...] = (),
) -> Any:
    """Clone a PEP 649 __annotate__ function with a filtered __classdict__ copy."""
    if not exclude_types or not isinstance(annotate, types.FunctionType):
        return annotate
    closure = annotate.__closure__
    code = annotate.__code__
    if not closure or "__classdict__" not in code.co_freevars:
        return annotate
    new_cells: list[Any] = []
    replaced = False
    for name, cell in zip(code.co_freevars, closure):
        if name == "__classdict__":
            try:
                source = cell.cell_contents
            except ValueError:
                source = None
            if isinstance(source, Mapping):
                filtered = {k: v for k, v in source.items() if not isinstance(v, exclude_types)}
                new_cells.append(types.CellType(filtered))
                replaced = True
                continue
        new_cells.append(cell)
    if not replaced:
        return annotate
    cloned = types.FunctionType(
        code,
        annotate.__globals__,
        annotate.__name__,
        annotate.__defaults__,
        tuple(new_cells),
    )
    cloned.__kwdefaults__ = annotate.__kwdefaults__
    return cloned


def get_class_annotations(
    clsdict: dict[str, Any],
    *,
    clsname: str = "",
    exclude_types: tuple[Type[Any], ...] = (),
) -> dict[str, Any]:
    """Extract raw annotations from a class namespace, supporting PEP 649 on Python 3.14+."""
    raw_annotations = clsdict.get("__annotations__")
    if raw_annotations is not None:
        return raw_annotations
    if sys.version_info >= (3, 14):
        import annotationlib
        annotate = annotationlib.get_annotate_from_class_namespace(clsdict)
        if annotate is not None:
            cloned = _clone_pep649_annotate(annotate, exclude_types=exclude_types)
            try:
                return annotationlib.call_annotate_function(cloned, annotationlib.Format.VALUE)
            except NameError as exc:
                prefix = f"Unresolved type annotation on {clsname!r}: " if clsname else ""
                raise NameError(f"{prefix}{exc}") from exc
            except AttributeError as exc:
                prefix = f"Unresolved type annotation on {clsname!r}: " if clsname else ""
                raise AttributeError(f"{prefix}{exc}") from exc
    return {}


def resolve_annotations(
    raw_annotations: dict[str, Type[Any]],
    module_name: str | None,
    localns: Optional[Mapping[str, Any]] = None,
    *,
    clsname: str = "",
) -> dict[str, Type[Any]]:
    """
    Partially taken from typing.get_type_hints.

    Resolve string or ForwardRef annotations into type objects, raising immediately
    if a field annotation cannot be resolved.
    """
    base_globals: Optional[Dict[str, Any]] = None
    if module_name:
        if module := sys.modules.get(module_name, None):
            base_globals = module.__dict__

    annotations: dict[str, Any] = {}
    for name, value in raw_annotations.items():
        val_ = _MAKE_FORWARD_REF(value) if isinstance(value, str) else value
        target = f"{clsname}.{name}" if clsname else name
        try:
            if _EVAL_TYPE_HAS_TYPE_PARAMS:
                val_ = _eval_type(val_, base_globals, localns, type_params=())
            else:
                val_ = _eval_type(val_, base_globals, localns)
        except NameError as exc:
            raise NameError(f"Unresolved type annotation {value!r} for field {target!r}: {exc}") from exc
        except AttributeError as exc:
            raise AttributeError(f"Unresolved type annotation {value!r} for field {target!r}: {exc}") from exc
        annotations[name] = val_
    return annotations


def flatten(items, ignore_types=(str, bytes)):
    for x in items:
        if isinstance(x, Iterable) and not isinstance(x, ignore_types):
            yield from flatten(x)
        else:
            yield x
