"""Held-out acceptance tests for change request 2 (the model never sees this file)."""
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


class V2(unittest.TestCase):
    def test_unchanged_order_not_upserted(self):
        r, c, s, z = run({None: ([o("1"), o("2")], None)}, data={"1": o("1")})
        self.assertEqual(sub(r, "stored", "unchanged"), {"stored": 1, "unchanged": 1})
        self.assertNotIn(("upsert", "1"), s.calls); self.assertNotIn(("upsert_many", ("1",)), s.calls)

    def test_changed_order_saved(self):
        r, c, s, z = run({None: ([o("1", total="10.00")], None)}, data={"1": o("1", total="5.00")})
        self.assertEqual(sub(r, "stored", "unchanged"), {"stored": 1, "unchanged": 0}); self.assertEqual(s.data["1"]["total"], "10.00")

    def test_cancelled_deleted_not_saved(self):
        r, c, s, z = run({None: ([o("3", "cancelled")], None)}, data={"3": o("3")})
        self.assertEqual(sub(r, "deleted", "stored"), {"deleted": 1, "stored": 0})
        self.assertNotIn("3", s.data); self.assertIn(("delete", "3"), s.calls)

    def test_summary_keys(self):
        r, c, s, z = run({None: ([o("1"), o("2", "test"), o("3", "cancelled")], None)})
        self.assertTrue({"fetched", "stored", "skipped", "unchanged", "deleted"} <= set(r))
        self.assertEqual(sub(r, "fetched", "stored", "skipped", "deleted"), {"fetched": 3, "stored": 1, "skipped": 1, "deleted": 1})


if __name__ == "__main__":
    unittest.main()
