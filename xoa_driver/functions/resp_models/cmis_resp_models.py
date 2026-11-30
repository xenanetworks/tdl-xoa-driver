from xoa_driver.misc import Hex

class CDBAdvertisement:
    def __init__(
        self,
        cdb_instances_supported: int,
        cdb_background_mode_supported: bool,
        cdb_auto_paging_supported: bool,
        cdb_max_pages_epl: int,
        cdb_read_write_length_extension: int,
        cdb_command_trigger_method: int,
        cdb_ext_max_busy_time: int,
        cdb_max_busy_spec_method: int,
        cdb_max_busy_time: int,
    ):
        self.cdb_instances_supported = cdb_instances_supported
        self.cdb_background_mode_supported = cdb_background_mode_supported
        self.cdb_auto_paging_supported = cdb_auto_paging_supported
        self.cdb_max_pages_epl = cdb_max_pages_epl
        self.cdb_read_write_length_extension = cdb_read_write_length_extension
        self.cdb_command_trigger_method = cdb_command_trigger_method
        self.cdb_ext_max_busy_time = cdb_ext_max_busy_time
        self.cdb_max_busy_spec_method = cdb_max_busy_spec_method
        self.cdb_max_busy_time = cdb_max_busy_time

    
    @classmethod
    def from_hex(cls, value: Hex) -> "CDBAdvertisement":
        data = bytes.fromhex(value)
        if len(data) != 4:
            raise ValueError(
                f"Expected 4 CDB advertisement bytes, got {len(data)}"
            )

        b163, b164, b165, b166 = data

        return cls(
            cdb_instances_supported=(b163 >> 6) & 0x03,
            cdb_background_mode_supported=bool(b163 & 0x20),
            cdb_auto_paging_supported=bool(b163 & 0x10),
            cdb_max_pages_epl=b163 & 0x0F,
            cdb_read_write_length_extension=b164,
            cdb_command_trigger_method=(b165 >> 7) & 0x01,
            cdb_ext_max_busy_time=b165 & 0x1F,
            cdb_max_busy_spec_method=(b166 >> 7) & 0x01,
            cdb_max_busy_time=b166 & 0x7F,
        )

