import inspect
import time
import unittest

from order_sync import SyncFailed, TransientError, sync_orders


def chain(*orders_per_page):
    """Pages keyed by cursor: the first under None, the rest under "c1", "c2", ..."""
    cursors = [None] + [f"c{i}" for i in range(1, len(orders_per_page))]
    next_cursors = cursors[1:] + [None]
    return {
        cursor: {"orders": orders, "next_cursor": next_cursor}
        for cursor, orders, next_cursor in zip(cursors, orders_per_page, next_cursors)
    }


def order(order_id, status="paid", total="12.00"):
    return {"id": order_id, "status": status, "total": total}


class FakeClient:
    """Serves pages by cursor; raises TransientError `failures[cursor]` times first."""

    def __init__(self, pages, failures=None):
        self.pages = pages
        self.failures = dict(failures or {})
        self.calls = []

    def list_orders(self, cursor):
        self.calls.append(cursor)
        if self.failures.get(cursor, 0) > 0:
            self.failures[cursor] -= 1
            raise TransientError(f"temporary failure at {cursor!r}")
        return self.pages[cursor]


class FakeStore:
    def __init__(self):
        self.upserts = []

    def upsert(self, order_id, order):
        self.upserts.append((order_id, order))


class SyncTestCase(unittest.TestCase):
    def sync(self, client):
        self.store = FakeStore()
        self.sleeps = []
        return sync_orders(client, self.store, sleep=self.sleeps.append)


class TestPaging(SyncTestCase):
    def test_single_page_stores_every_order(self):
        a, b = order("A1"), order("A2", status="shipped")
        client = FakeClient(chain([a, b]))

        result = self.sync(client)

        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})
        self.assertEqual(self.store.upserts, [("A1", a), ("A2", b)])
        self.assertEqual(client.calls, [None])

    def test_fetches_every_page_in_order(self):
        a, b, c = order("A1"), order("B1"), order("C1")
        client = FakeClient(chain([a], [b], [c]))

        result = self.sync(client)

        self.assertEqual(client.calls, [None, "c1", "c2"])
        self.assertEqual([order_id for order_id, _ in self.store.upserts], ["A1", "B1", "C1"])
        self.assertEqual(result, {"fetched": 3, "stored": 3, "skipped": 0})

    def test_upserts_the_order_dict_unchanged(self):
        a = order("A17", total="99.50")
        self.sync(FakeClient(chain([a])))

        self.assertIs(self.store.upserts[0][1], a)
        self.assertEqual(a, {"id": "A17", "status": "paid", "total": "99.50"})

    def test_empty_pages_are_followed_and_counted_as_zero(self):
        a = order("B1")
        client = FakeClient(chain([], [a], []))

        result = self.sync(client)

        self.assertEqual(client.calls, [None, "c1", "c2"])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_no_orders_at_all(self):
        result = self.sync(FakeClient(chain([])))

        self.assertEqual(result, {"fetched": 0, "stored": 0, "skipped": 0})
        self.assertEqual(self.store.upserts, [])

    def test_no_sleep_when_nothing_fails(self):
        self.sync(FakeClient(chain([order("A1")], [order("B1")])))

        self.assertEqual(self.sleeps, [])


class TestSkipping(SyncTestCase):
    def test_test_orders_are_skipped_and_counted(self):
        paid, test1, test2 = order("A1"), order("T1", status="test"), order("T2", status="test")
        client = FakeClient(chain([paid, test1], [test2]))

        result = self.sync(client)

        self.assertEqual(result, {"fetched": 3, "stored": 1, "skipped": 2})
        self.assertEqual(self.store.upserts, [("A1", paid)])

    def test_only_the_exact_status_test_is_skipped(self):
        others = [order("A1", status="Test"), order("A2", status="testing"), order("A3", status="refunded")]

        result = self.sync(FakeClient(chain(others)))

        self.assertEqual(result, {"fetched": 3, "stored": 3, "skipped": 0})

    def test_counts_add_up_across_pages(self):
        pages = chain(
            [order("A1"), order("T1", status="test")],
            [order("T2", status="test")],
            [order("C1"), order("C2")],
        )

        result = self.sync(FakeClient(pages))

        self.assertEqual(result, {"fetched": 5, "stored": 3, "skipped": 2})
        self.assertEqual(result["fetched"], result["stored"] + result["skipped"])


class TestRetries(SyncTestCase):
    def test_one_failure_is_retried_after_sleeping_1(self):
        a = order("A1")
        client = FakeClient(chain([a]), failures={None: 1})

        result = self.sync(client)

        self.assertEqual(client.calls, [None, None])
        self.assertEqual(self.sleeps, [1])
        self.assertEqual(self.store.upserts, [("A1", a)])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_two_failures_sleep_1_then_2_and_third_attempt_succeeds(self):
        client = FakeClient(chain([order("A1")]), failures={None: 2})

        result = self.sync(client)

        self.assertEqual(client.calls, [None, None, None])
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_retry_uses_the_same_cursor_on_a_later_page(self):
        client = FakeClient(chain([order("A1")], [order("B1")]), failures={"c1": 1})

        self.sync(client)

        self.assertEqual(client.calls, [None, "c1", "c1"])
        self.assertEqual(self.sleeps, [1])

    def test_attempts_are_counted_per_page(self):
        pages = chain([order("A1")], [order("B1")], [order("C1")])
        client = FakeClient(pages, failures={None: 2, "c1": 2, "c2": 2})

        result = self.sync(client)

        self.assertEqual(client.calls, [None] * 3 + ["c1"] * 3 + ["c2"] * 3)
        self.assertEqual(self.sleeps, [1, 2, 1, 2, 1, 2])
        self.assertEqual(result, {"fetched": 3, "stored": 3, "skipped": 0})

    def test_three_failures_raise_sync_failed_with_the_cursor(self):
        client = FakeClient(chain([order("A1")]), failures={None: 3})

        with self.assertRaises(SyncFailed) as caught:
            self.sync(client)

        self.assertIsNone(caught.exception.cursor)
        self.assertEqual(client.calls, [None, None, None])
        self.assertEqual(self.sleeps, [1, 2])  # no sleep after the last attempt
        self.assertIsInstance(caught.exception.__cause__, TransientError)
        self.assertEqual(self.store.upserts, [])

    def test_sync_failed_on_a_later_page_keeps_the_earlier_pages(self):
        a = order("A1")
        pages = chain([a], [order("B1")], [order("C1")])
        client = FakeClient(pages, failures={"c1": 5})

        with self.assertRaises(SyncFailed) as caught:
            self.sync(client)

        self.assertEqual(caught.exception.cursor, "c1")
        self.assertEqual(client.calls, [None, "c1", "c1", "c1"])
        self.assertEqual(self.store.upserts, [("A1", a)])

    def test_other_errors_are_not_retried(self):
        class BrokenClient:
            calls = 0

            def list_orders(self, cursor):
                BrokenClient.calls += 1
                raise ValueError("bad response")

        with self.assertRaises(ValueError):
            self.sync(BrokenClient())

        self.assertEqual(BrokenClient.calls, 1)
        self.assertEqual(self.sleeps, [])

    def test_store_errors_propagate_without_retry(self):
        class FailingStore:
            def upsert(self, order_id, order):
                raise RuntimeError("disk full")

        client = FakeClient(chain([order("A1")]))
        sleeps = []

        with self.assertRaises(RuntimeError):
            sync_orders(client, FailingStore(), sleep=sleeps.append)

        self.assertEqual(client.calls, [None])
        self.assertEqual(sleeps, [])


class TestInterface(unittest.TestCase):
    def test_sleep_defaults_to_time_sleep(self):
        default = inspect.signature(sync_orders).parameters["sleep"].default
        self.assertIs(default, time.sleep)

    def test_sync_failed_is_an_exception_with_a_cursor(self):
        error = SyncFailed("c9")
        self.assertIsInstance(error, Exception)
        self.assertEqual(error.cursor, "c9")
        self.assertIn("c9", str(error))

    def test_transient_error_is_an_exception(self):
        self.assertTrue(issubclass(TransientError, Exception))


if __name__ == "__main__":
    unittest.main()
