import unittest
from solution import count_vowels

class CountVowelsTests(unittest.TestCase):
    def test_regular_word(self):
        self.assertEqual(count_vowels("молоко"), 3)

    def test_uppercase_letters(self):
        self.assertEqual(count_vowels("АУЫ"), 3)

    def test_letter_yo(self):
        self.assertEqual(count_vowels("Ёж"), 1)

    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("стр"), 0)

    def test_non_string_is_invalid(self):
        with self.assertRaises(ValueError):
            count_vowels(123)

if __name__ == "__main__":
    unittest.main()
