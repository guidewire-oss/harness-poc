import unittest

from inventory import InsufficientStockError, Item, Stock


def bolts(quantity: int = 10) -> Item:
    return Item(sku="BOLT-6", name="Bolt M6", quantity=quantity, reorder_level=5, unit_cost_cents=12)


class StockTest(unittest.TestCase):
    def setUp(self) -> None:
        self.stock = Stock()
        self.stock.add_item(bolts())

    def test_add_duplicate_sku_raises(self):
        with self.assertRaises(ValueError):
            self.stock.add_item(bolts())

    def test_unknown_sku_raises(self):
        with self.assertRaises(KeyError):
            self.stock.receive("NUT-6", 1)

    def test_receive_adds_units(self):
        self.stock.receive("BOLT-6", 5)
        self.assertEqual(self.stock.item("BOLT-6").quantity, 15)

    def test_receive_rejects_zero(self):
        with self.assertRaises(ValueError):
            self.stock.receive("BOLT-6", 0)

    def test_ship_removes_units(self):
        self.stock.ship("BOLT-6", 3)
        self.assertEqual(self.stock.item("BOLT-6").quantity, 7)

    def test_ship_more_than_on_hand_raises(self):
        with self.assertRaises(InsufficientStockError):
            self.stock.ship("BOLT-6", 11)
        self.assertEqual(self.stock.item("BOLT-6").quantity, 10)

    def test_ship_rejects_negative(self):
        with self.assertRaises(ValueError):
            self.stock.ship("BOLT-6", -1)

    def test_needs_reorder_at_or_below_level(self):
        self.stock.add_item(Item(sku="NUT-6", name="Nut M6", quantity=5, reorder_level=5, unit_cost_cents=4))
        self.assertEqual([item.sku for item in self.stock.needs_reorder()], ["NUT-6"])

    def test_value_cents(self):
        self.assertEqual(self.stock.value_cents(), 120)


if __name__ == "__main__":
    unittest.main()
