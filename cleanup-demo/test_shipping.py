import unittest

from shipping import calculate_shipping


class CalculateShippingTest(unittest.TestCase):
    def test_below_free_threshold(self):
        self.assertEqual(calculate_shipping(49999), 3000)

    def test_at_free_threshold(self):
        self.assertEqual(calculate_shipping(50000), 0)

    def test_remote_below_free_threshold(self):
        self.assertEqual(calculate_shipping(49999, remote_area=True), 6000)

    def test_remote_at_free_threshold(self):
        self.assertEqual(calculate_shipping(50000, remote_area=True), 3000)


if __name__ == "__main__":
    unittest.main()
