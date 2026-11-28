# Change request 3

Everything in SPEC.md and CHANGE2.md still holds except as changed here.

1. The store now has `store.upsert_many(items)`, where `items` is a list of `(order_id, order)` pairs. To reduce load, save the orders of each page with one call to `upsert_many`, in page order, instead of calling `upsert`. Do not call `upsert_many` for a page with nothing to save. `get` and `delete` are used as before.
2. During one sync the API may return the same order id on more than one page. Process each order id at most once per sync: the first occurrence is handled as before; later occurrences are only counted, in `"fetched"` and in a new `"duplicates"` entry of the returned dict.

Update your tests.
