import unittest
from main import remainder

class Test(unittest.TestCase):
        def test_positive_numbers(self):
            self.assertEqual(remainder(10, 3), 1)
            self.assertEqual(remainder(20, 5), 0)
            self.assertEqual(remainder(7, 4), 3)

        def test_division_by_zero(self):
            self.assertRaises(ZeroDivisionError, remainder, 2, 2)

if __name__ == '__main__':
    unittest.main()