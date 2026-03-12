import unittest
from string_calculator import Add

class  TestStringCalculator(unittest.TestCase):

    #pusty string
    def test_empty_string(self):
        self.assertEqual(Add(''), 0)

    #jedna liczba
    def test_single_number(self):
        self.assertEqual(Add('1'), 1)

    #dwie liczby
    def test_two_numbers(self):
        self.assertEqual(Add('1,2'), 3)

    #wiele liczb
    def test_many_numbers(self):
        self.assertEqual(Add('1,2,3,4'), 10)

    #nowa linia
    def test_new_line_delimiter(self):
        self.assertEqual(Add('1\n2,3'), 6)

    #nowa linia 2
    def test_new_line(self):
        with self.assertRaises(ValueError):
            Add('1,\n')

    #pusty element
    def test_invalid_comma(self):
        with self.assertRaises(ValueError):
            Add('1,')

    #dla liczb ujemnych
    def test_negative_numbers(self):
        with self.assertRaises(ValueError):
            Add('1,-2')



if __name__ == '__main__':
    unittest.main()