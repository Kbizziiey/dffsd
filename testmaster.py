# test_mastermind.py
import unittest
from mastermind import compare_codes

class TestMastermind(unittest.TestCase):

    def test_all_correct(self):
        self.assertEqual(compare_codes("RGBY", "RGBY"), (4, 0))

    def test_none_correct(self):
        self.assertEqual(compare_codes("RGBY", "OOOO"), (0, 0))

    def test_some_correct(self):
        self.assertEqual(compare_codes("RGBY", "RGOO"), (2, 0))

    def test_correct_and_correctish(self):
        self.assertEqual(compare_codes("RGBY", "RYGO"), (1, 2))

    def test_all_correctish(self):
        self.assertEqual(compare_codes("RGBY", "YBGR"), (0, 4))

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            compare_codes("RGBY", "RGB")

if __name__ == "__main__":
    unittest.main()
