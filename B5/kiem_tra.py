import unittest
from ton_kho import first_out_of_stock


class TestFirstOutOfStock(unittest.TestCase):

    def test_first_out_of_stock(self):
        products = [
            {"code": "SP01", "stock": 12},
            {"code": "SP02", "stock": 0},
            {"code": "SP03", "stock": 5},
            {"code": "SP04", "stock": -2},
            {"code": "SP05", "stock": 30},
            {"code": "SP06", "stock": 0}
        ]

        self.assertEqual(
            first_out_of_stock(products),
            ("SP02", 2)
        )

    def test_all_products_in_stock(self):
        products = [
            {"code": "SP01", "stock": 12},
            {"code": "SP02", "stock": 5},
            {"code": "SP03", "stock": 30}
        ]

        self.assertEqual(
            first_out_of_stock(products),
            (None, 3)
        )

    def test_negative_stock(self):
        products = [
            {"code": "SP01", "stock": 12},
            {"code": "SP04", "stock": -2},
            {"code": "SP05", "stock": 30}
        ]

        self.assertEqual(
            first_out_of_stock(products),
            ("SP04", 2)
        )

    def test_empty_products(self):
        self.assertEqual(
            first_out_of_stock([]),
            (None, 0)
        )

    def test_1000_products(self):
        full = [{"code": "SP", "stock": 9}] * 999

        first = [{"code": "SPX", "stock": 0}] + full
        last = full + [{"code": "SPX", "stock": 0}]

        self.assertEqual(
            first_out_of_stock(first),
            ("SPX", 1)
        )

        self.assertEqual(
            first_out_of_stock(last),
            ("SPX", 1000)
        )


if __name__ == "__main__":
    unittest.main()