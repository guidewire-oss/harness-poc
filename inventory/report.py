"""The purchase list for items that need reordering."""

from inventory.stock import Stock


def _x(i):
    return i.reorder_level * 2 - i.quantity


def reorder_report(stock: Stock) -> list[str]:
    """One line per item to reorder, then a total line."""
    lines = []
    total = 0
    for i in stock.needs_reorder():
        cost = i.quantity * i.unit_cost_cents
        total += cost
        lines.append(f"{i.sku} {i.name}: order {_x(i)}, {cost / 100:.2f}")
    lines.append(f"total {total / 100:.2f}")
    return lines
