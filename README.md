# inventory

A small stock ledger for a shop's stockroom. Standard library only (Python 3.10+).

```python
from inventory import Item, Stock

stock = Stock()
stock.add_item(Item(sku="BOLT-6", name="Bolt M6", quantity=0, reorder_level=20, unit_cost_cents=12))
stock.receive("BOLT-6", 50)
stock.ship("BOLT-6", 50)          # every unit on hand can be shipped
stock.needs_reorder()             # items at or below their reorder level
stock.value_cents()               # quantity x unit cost, summed
```

`ship` raises `InsufficientStockError` only when asked for more units than are on hand.

## Tests

```
python3 -m unittest discover -s tests -t .
```

This repository is the demo target of the kagent coding agents. Its bug and missing
feature are planted on purpose.
