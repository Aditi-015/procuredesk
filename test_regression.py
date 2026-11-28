import unittest
from workflows import quote


class RegressionTests(unittest.TestCase):

    def test_quote_zero_freight(self):
        self.assertEqual(quote(3, 425, 0), 1275)

    def test_quote_zero_units(self):
        self.assertEqual(quote(0, 200, 50), 50)


if __name__ == "__main__":
    unittest.main()