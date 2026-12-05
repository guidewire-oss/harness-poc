"""Items on hand, and the movements that change them."""

from dataclasses import dataclass


class InsufficientStockError(Exception):
    """Raised when a shipment asks for more units than are on hand."""


@dataclass
class Item:
    sku: str
    name: str
    quantity: int
    reorder_level: int
    unit_cost_cents: int


class Stock:
    """The stockroom: items by SKU."""

    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    def add_item(self, item: Item) -> None:
        """Start tracking an item. Raises ValueError if its SKU is already tracked."""
        if item.sku in self._items:
            raise ValueError(f"{item.sku} is already tracked")
        self._items[item.sku] = item

    def item(self, sku: str) -> Item:
        """The item with this SKU. Raises KeyError for an unknown SKU."""
        return self._items[sku]

    def receive(self, sku: str, quantity: int) -> None:
        """Add delivered units. Raises ValueError unless quantity is positive."""
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self.item(sku).quantity += quantity

    def ship(self, sku: str, quantity: int) -> None:
        """Remove shipped units. Raises InsufficientStockError if fewer are on hand."""
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        item = self.item(sku)
        if quantity >= item.quantity:
            raise InsufficientStockError(f"{sku}: {item.quantity} on hand, {quantity} asked")
        item.quantity -= quantity

    def needs_reorder(self) -> list[Item]:
        """Items at or below their reorder level, by SKU."""
        return [item for sku, item in sorted(self._items.items()) if item.quantity <= item.reorder_level]

    def value_cents(self) -> int:
        """The cost of everything on hand, in cents."""
        return sum(item.quantity * item.unit_cost_cents for item in self._items.values())
