# Change request 2

Everything in SPEC.md still holds except as changed here. The store now also has `store.get(order_id)` (returns the saved order or `None`) and `store.delete(order_id)`.

1. Before saving an order, call `store.get(order["id"])`. If it returns an order equal to the new one, do not call `upsert`; count it as unchanged.
2. Orders with status `"cancelled"` are removed: call `store.delete(order["id"])` and count them as deleted. Do not save them.
3. The returned dict gains `"unchanged"` and `"deleted"`. `"stored"` now counts only orders actually passed to `upsert`.

Update your tests.
