from __future__ import annotations
from ._utils import *
from ._constants import *

def get_cdb_coarse_status(cdb_status: int) -> CdbCommandCoarseStatus:
    """Convert CDB status to CDB command coarse status

    :param cdb_status: CDB status
    :type cdb_status: int
    :raises ValueError: value error if CDB status is invalid
    :return: CDB command coarse status
    :rtype: CdbCommandCoarseStatus
    """
    if cdb_status & 0x80 == 0x80:
        return CdbCommandCoarseStatus.IN_PROGRESS
    elif cdb_status & 0xC0 == 0x40:
        return CdbCommandCoarseStatus.FAILED
    elif cdb_status & 0x01 == 0x01:
        return CdbCommandCoarseStatus.SUCCESS
    elif cdb_status == 0x00:
        return CdbCommandCoarseStatus.NA
    else:
        raise ValueError(f"Invalid CDB status: {cdb_status}")
    

def check_erased_byte(data_block: str, erased_byte: str) -> bool:
    """Check erased byte against data block

    :param data_block: data block hex string
    :type data_block: str
    :param erased_byte: erased byte hex string
    :type erased_byte: str
    :return: True if data block matches erased byte pattern, False otherwise
    :rtype: bool
    """
    data_block = data_block.lower()
    erased_byte = erased_byte.lower()
    if data_block.startswith("0x"):
        data_block = data_block[2:]
    if erased_byte.startswith("0x"):
        erased_byte = erased_byte[2:]

    if len(erased_byte) != 2 or not data_block or len(data_block) % 2 != 0:
        return False

    try:
        data = bytes.fromhex(data_block)
        erased = bytes.fromhex(erased_byte)
    except ValueError:
        return False

    return (
        len(erased) == 1
        and len(data) * 2 == len(data_block)
        and all(byte == erased[0] for byte in data)
    )