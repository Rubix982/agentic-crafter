# Order sync

Write a Python module `order_sync.py` (standard library only) that copies orders from a remote orders API into a local store. The API client and the store are passed in; your code never creates them.

The module must define:

    class TransientError(Exception): ...      # raised by the client for temporary failures
    class SyncFailed(Exception): ...          # has an attribute `cursor`
    def sync_orders(client, store, sleep=time.sleep) -> dict

The collaborators:

- `client.list_orders(cursor)` returns one page: `{"orders": [...], "next_cursor": str or None}`. Pass `None` as the cursor for the first page, then each page's `next_cursor`, until it is `None`. It may raise `TransientError` (the one defined in your module).
- Each order is a dict like `{"id": "A17", "status": "paid", "total": "12.00"}`.
- `store.upsert(order_id, order)` saves an order.

Rules:

1. Fetch every page, in order.
2. If `client.list_orders` raises `TransientError`, retry the same cursor. Make at most 3 attempts per page. Call `sleep(1)` after the first failed attempt and `sleep(2)` after the second. If the third attempt fails, raise `SyncFailed` with `cursor` set to the cursor that failed.
3. Orders with status `"test"` are skipped. Every other order is saved with `store.upsert(order["id"], order)`.
4. Return `{"fetched": ..., "stored": ..., "skipped": ...}`: the number of orders received, saved and skipped.

Write unit tests in `test_order_sync.py` (unittest; `unittest.mock` is allowed). The tests must not use the network or really sleep.
