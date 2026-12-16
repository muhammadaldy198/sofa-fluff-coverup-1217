import os
import struct
import unittest


class EntryTest(unittest.TestCase):
    def test_gate(self) -> None:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cartoon.jpg")
        with open(path, "rb") as handle:
            data = handle.read()
        self.assertLessEqual(len(data), 1048576)
        self.assertEqual(data[:2], b"\xff\xd8")
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            if data[i + 1] in (0xC0, 0xC1, 0xC2):
                height, width = struct.unpack(">HH", data[i + 5:i + 9])
                self.assertEqual((width, height), (1024, 1024))
                return
            i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
        self.fail("no JPEG frame header")


if __name__ == "__main__":
    unittest.main()
