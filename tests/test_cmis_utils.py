import unittest

from xoa_driver.functions.cmis._utils import check_erased_byte


class TestCheckErasedByte(unittest.TestCase):
    def test_matches(self) -> None:
        cases = [
            ("0xffff", "0xFF"),
            ("0x0000", "0x00"),
            ("0x0f0f", "0x0F"),
            ("FfFf", "fF"),
            ("0XabAB", "Ab"),
            ("ab", "0XAB"),
        ]
        for data_block, erased_byte in cases:
            with self.subTest(data_block=data_block, erased_byte=erased_byte):
                self.assertTrue(check_erased_byte(data_block, erased_byte))

    def test_rejects_mismatched_bytes(self) -> None:
        cases = [
            ("0x00ff", "0xFF"),
            ("0xff00", "0xFF"),
            ("0x0001", "0x00"),
            ("0x0f1f", "0x0f"),
        ]
        for data_block, erased_byte in cases:
            with self.subTest(data_block=data_block, erased_byte=erased_byte):
                self.assertFalse(check_erased_byte(data_block, erased_byte))

    def test_rejects_invalid_input(self) -> None:
        cases = [
            ("", "ff"),
            ("0x", "ff"),
            ("fff", "ff"),
            ("gg", "gg"),
            ("ff gg", "ff"),
            ("ff ff", "ff"),
            ("ff  ", "ff"),
            ("ff", ""),
            ("ff", "f"),
            ("ffff", "ffff"),
            ("ff", "  "),
        ]
        for data_block, erased_byte in cases:
            with self.subTest(data_block=data_block, erased_byte=erased_byte):
                self.assertFalse(check_erased_byte(data_block, erased_byte))


if __name__ == "__main__":
    unittest.main()
