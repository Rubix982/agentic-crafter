"""Held-out acceptance tests for change request 3 (the model never sees this file)."""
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


class V3(unittest.TestCase):
    def test_one_upsert_many_per_page(self):
        r, c, s, z = run({None: ([o("1"), o("2")], "c2"), "c2": ([o("3")], None)})
        batches = [x for x in s.calls if x[0] == "upsert_many"]
        self.assertEqual(batches, [("upsert_many", ("1", "2")), ("upsert_many", ("3",))])
        self.assertFalse([x for x in s.calls if x[0] == "upsert"])

    def test_no_call_for_page_with_nothing_to_save(self):
        r, c, s, z = run({None: ([o("1", "test"), o("2")], None)}, data={"2": o("2")})
        self.assertFalse([x for x in s.calls if x[0] in ("upsert", "upsert_many")])

    def test_duplicate_ids_processed_once_first_wins(self):
        r, c, s, z = run({None: ([o("1", total="1.00")], "c2"), "c2": ([o("1", total="9.00"), o("2")], None)})
        self.assertEqual(sub(r, "fetched", "duplicates", "stored"), {"fetched": 3, "duplicates": 1, "stored": 2})
        self.assertEqual(s.data["1"]["total"], "1.00")

    def test_mixed_page(self):
        r, c, s, z = run({None: ([o("1"), o("2", "cancelled"), o("3", "test"), o("4")], None)}, data={"2": o("2"), "4": o("4")})
        self.assertEqual(sub(r, "stored", "deleted", "skipped", "unchanged"), {"stored": 1, "deleted": 1, "skipped": 1, "unchanged": 1})
        self.assertIn(("upsert_many", ("1",)), s.calls)


if __name__ == "__main__":
    unittest.main()
