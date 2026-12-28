import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from xoa_driver.functions.cmis import cdb


class TestFirmwareDownloadErasedByte(unittest.IsolatedAsyncioTestCase):
    async def test_passes_erased_byte_as_hex(self) -> None:
        features = SimpleNamespace(
            start_cmd_payload_size=0,
            erased_byte=0,
            abort_cmd=1,
            copy_cmd=0,
            skipping_erased_blocks=1,
            hitless_restart=0,
            max_duration_coding=0,
            max_duration_start=0,
            max_duration_abort=0,
            max_duration_write=0,
            max_duration_complete=0,
            max_duration_copy=0,
            write_mechanism=cdb.WriteMechanism.LPL_ONLY,
            read_write_length_ext=0,
        )
        with (
            patch.object(cdb, "cdb_instances_supported_reply", new_callable=AsyncMock, return_value=1),
            patch.object(cdb, "cmd_0041h_fw_mgmt_features_reply", new_callable=AsyncMock, return_value=features),
            patch.object(cdb, "_write_data_block_loop", new_callable=AsyncMock, return_value=True) as write_loop,
        ):
            for value, expected in [(0, "0x00"), (15, "0x0F"), (255, "0xFF")]:
                with self.subTest(value=value):
                    features.erased_byte = value
                    result = await cdb.firmware_download_procedure(
                        "port", 0, "firmware.bin", False, False
                    )
                    self.assertTrue(result)
                    self.assertEqual(write_loop.await_args.args[4], expected)


if __name__ == "__main__":
    unittest.main()
