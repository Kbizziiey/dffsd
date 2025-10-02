# test_number_representations.py
import unittest
from number_representations import to_roman_numeral

class TestRomanNumerals(unittest.TestCase):

    def test_basic_numbers(self):
        self.assertEqual(to_roman_numeral(1), "I")
        self.assertEqual(to_roman_numeral(5), "V")
        self.assertEqual(to_roman_numeral(10), "X")
        self.assertEqual(to_roman_numeral(50), "L")
        self.assertEqual(to_roman_numeral(100), "C")
        self.assertEqual(to_roman_numeral(500), "D")
        self.assertEqual(to_roman_numeral(1000), "M")

    def test_subtractive_notation(self):
        self.assertEqual(to_roman_numeral(4), "IV")
        self.assertEqual(to_roman_numeral(9), "IX")
        self.assertEqual(to_roman_numeral(40), "XL")
        self.assertEqual(to_roman_numeral(90), "XC")
        self.assertEqual(to_roman_numeral(400), "CD")
        self.assertEqual(to_roman_numeral(900), "CM")

    def test_composite_numbers(self):
        self.assertEqual(to_roman_numeral(58), "LVIII")   # L (50) + V (5) + III (3)
        self.assertEqual(to_roman_numeral(1994), "MCMXCIV")  # 1000 + 900 + 90 + 4
        self.assertEqual(to_roman_numeral(2023), "MMXXIII")

    def test_invalid_numbers(self):
        with self.assertRaises(ValueError):
            to_roman_numeral(0)
        with self.assertRaises(ValueError):
            to_roman_numeral(4000)
        with self.assertRaises(ValueError):
            to_roman_numeral(-5)

if __name__ == "__main__":
    unittest.main()
