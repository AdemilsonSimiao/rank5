from unittest import TestCase
from level1.py_nebular_compressor import py_nebular_compressor


class TestNebularCompressor(TestCase):
    def test_nebular_compressor(self) -> None:
        print(self.assertEqual(py_nebular_compressor("compress", "abc"), ("abc")))
        print(self.assertEqual(py_nebular_compressor("compress", "aabcccccaaa"), ("a2bc5a3")))
        print(self.assertEqual(py_nebular_compressor("compress", "aaaaaaaaaaaaa"), ("a9a4")))
        print(self.assertEqual(py_nebular_compressor("decompress", "a2bc5a3"), ("aabcccccaaa")))
        print(self.assertEqual(py_nebular_compressor("decompress", "a9a4"), ("aaaaaaaaaaaaa")))
        print(self.assertEqual(py_nebular_compressor("compress", ""), ("")))
        print(self.assertEqual(py_nebular_compressor("decompress", ""), ("")))
        print(self.assertEqual(py_nebular_compressor("invalid", "abc"), ("Error")))

