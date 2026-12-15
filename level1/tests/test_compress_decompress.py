from unittest import TestCase
from level1.py_compress_decompress import compress, decompress


class TestCompressDecompress(TestCase):
    def test_compress_decompress(self) -> None:
        print(self.assertEqual(compress("aabcccccaaa"), ("a2bc5a3")))
        print(self.assertEqual(decompress("a2bc5a3"), ("aabcccccaaa")))
        print(self.assertEqual(compress(""), ("")))
