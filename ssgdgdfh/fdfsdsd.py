# test_math_utilities.py

import unittest
from math_utilities import is_even, is_prime

class TestMathUtilities(unittest.TestCase):

    # Test cases for is_even function
    def test_is_even(self):
        self.assertTrue(is_even(2))  # 2 is even
        self.assertTrue(is_even(0))  # 0 is even
        self.assertFalse(is_even(1))  # 1 is odd
        self.assertFalse(is_even(-1))  # Negative odd number
        self.assertTrue(is_even(-2))  # Negative even number

    # Test cases for is_prime function
    def test_is_prime(self):
        self.assertFalse(is_prime(0))  # 0 is not prime
        self.assertFalse(is_prime(1))  # 1 is not prime
        self.assertTrue(is_prime(2))   # 2 is prime (smallest prime number)
        self.assertTrue(is_prime(3))   # 3 is prime
        self.assertFalse(is_prime(4))  # 4 is not prime
        self.assertTrue(is_prime(11))  # 11 is prime
        self.assertFalse(is_prime(25)) # 25 is not prime
        self.assertFalse(is_prime(-5)) # Negative numbers cannot be prime
        self.assertTrue(is_prime(97))  # 97 is prime

if __name__ == '__main__':
    unittest.main()
