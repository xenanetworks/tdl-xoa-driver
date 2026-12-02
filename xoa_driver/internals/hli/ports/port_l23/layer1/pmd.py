from typing import (
    TYPE_CHECKING,
    Tuple,
)
if TYPE_CHECKING:
    from xoa_driver.internals.core import interfaces as itf
from xoa_driver.internals.commands import (
    PL1_PHY_REACH
)

from xoa_driver import enums


class EdunPmdLayer:
    """Edun PMD layer"""

    def __init__(self, conn: "itf.IConnection", module_id: int, port_id: int, serdes_xindex: int) -> None:
        self.reach_mode = PL1_PHY_REACH(conn, module_id, port_id, serdes_xindex)
        """GET/SET Reach Mode Configurations. (only for Edun)

        :type: PL1_PHY_REACH
        """