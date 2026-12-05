import unittest

from inventory import Stock
from inventory.report import reorder_report


class ReportTest(unittest.TestCase):
    def test_empty_stock_has_only_total(self):
        self.assertEqual(reorder_report(Stock()), ["total 0.00"])


if __name__ == "__main__":
    unittest.main()
