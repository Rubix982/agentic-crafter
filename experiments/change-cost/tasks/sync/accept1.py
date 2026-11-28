"""Held-out acceptance tests for spec 1 (the model never sees this file)."""
import unittest
import order_sync


def o(i, status="paid", total="10.00"):
    return {"id": i, "status": status, "total": total}


class FakeClient:
    def __init__(self, pages, failures=None):  # pages: {cursor: ([orders], next_cursor)}
        self.pages, self.failures, self.calls = pages, dict(failures or {}), []

    def list_orders(self, cursor):
        self.calls.append(cursor)
        if self.failures.get(cursor, 0) > 0:
            self.failures[cursor] -= 1
            raise order_sync.TransientError("temporary")
        orders, nxt = self.pages[cursor]
        return {"orders": [dict(x) for x in orders], "next_cursor": nxt}


class FakeStore:
    def __init__(self, data=None):
        self.data, self.calls = dict(data or {}), []

    def upsert(self, oid, order):
        self.calls.append(("upsert", oid)); self.data[oid] = order

    def upsert_many(self, items):
        items = list(items); self.calls.append(("upsert_many", tuple(i for i, _ in items))); self.data.update(dict(items))

    def get(self, oid):
        self.calls.append(("get", oid)); return self.data.get(oid)

    def delete(self, oid):
        self.calls.append(("delete", oid)); self.data.pop(oid, None)


class Sleeps(list):
    def __call__(self, seconds):
        self.append(seconds)


def run(pages, failures=None, data=None):
    c, s, z = FakeClient(pages, failures), FakeStore(data), Sleeps()
    return order_sync.sync_orders(c, s, sleep=z), c, s, z


def sub(summary, *keys):
    return {k: summary[k] for k in keys}


class V1(unittest.TestCase):
    def test_fetches_all_pages_in_order(self):
        r, c, s, z = run({None: ([o("1"), o("2")], "c2"), "c2": ([o("3")], None)})
        self.assertEqual(sub(r, "fetched", "stored", "skipped"), {"fetched": 3, "stored": 3, "skipped": 0})
        self.assertEqual(set(s.data), {"1", "2", "3"}); self.assertEqual(c.calls, [None, "c2"])

    def test_skips_test_orders(self):
        r, c, s, z = run({None: ([o("1", "test"), o("2")], None)})
        self.assertEqual(sub(r, "fetched", "stored", "skipped"), {"fetched": 2, "stored": 1, "skipped": 1})
        self.assertNotIn("1", s.data)

    def test_retries_with_backoff_then_succeeds(self):
        r, c, s, z = run({None: ([o("1")], None)}, failures={None: 2})
        self.assertEqual(list(z), [1, 2]); self.assertEqual(r["stored"], 1); self.assertEqual(c.calls, [None, None, None])

    def test_gives_up_after_three_attempts(self):
        with self.assertRaises(order_sync.SyncFailed) as cm:
            run({None: ([o("1")], "c2"), "c2": ([o("2")], None)}, failures={"c2": 3})
        self.assertEqual(cm.exception.cursor, "c2")

    def test_backoff_before_giving_up(self):
        c, s, z = FakeClient({None: ([], None)}, {None: 3}), FakeStore(), Sleeps()
        with self.assertRaises(order_sync.SyncFailed):
            order_sync.sync_orders(c, s, sleep=z)
        self.assertEqual(list(z), [1, 2]); self.assertEqual(len(c.calls), 3)

    def test_no_sleep_without_failures(self):
        r, c, s, z = run({None: ([o("1")], "c2"), "c2": ([o("2")], None)})
        self.assertEqual(list(z), [])

    def test_empty(self):
        r, c, s, z = run({None: ([], None)})
        self.assertEqual(sub(r, "fetched", "stored", "skipped"), {"fetched": 0, "stored": 0, "skipped": 0})


if __name__ == "__main__":
    unittest.main()
