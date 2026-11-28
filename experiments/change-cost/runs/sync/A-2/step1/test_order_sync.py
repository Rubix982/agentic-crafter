import inspect
import time
import unittest

from order_sync import SyncFailed, TransientError, sync_orders


class FakeClient:
    """Scripted client.

    ``script`` maps a cursor to a list of outcomes, one per call with that
    cursor. An outcome is either a page dict (returned) or an exception
    instance (raised). Every call is recorded in ``calls``.
    """

    def __init__(self, script):
        self.script = {cursor: list(outcomes) for cursor, outcomes in script.items()}
        self.calls = []

    def list_orders(self, cursor):
        self.calls.append(cursor)
        outcomes = self.script.get(cursor)
        if not outcomes:
            raise AssertionError("unexpected list_orders call with cursor %r" % (cursor,))
        outcome = outcomes.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome


class FakeStore:
    def __init__(self):
        self.upserts = []

    def upsert(self, order_id, order):
        self.upserts.append((order_id, order))


class FakeSleep:
    def __init__(self):
        self.calls = []

    def __call__(self, seconds):
        self.calls.append(seconds)


def page(orders, next_cursor=None):
    return {"orders": orders, "next_cursor": next_cursor}


def order(order_id, status="paid", total="12.00"):
    return {"id": order_id, "status": status, "total": total}


class SyncOrdersPagingTest(unittest.TestCase):
    def setUp(self):
        self.store = FakeStore()
        self.sleep = FakeSleep()

    def test_single_page_stores_all_orders(self):
        a, b = order("A1"), order("A2", status="shipped")
        client = FakeClient({None: [page([a, b])]})

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})
        self.assertEqual(client.calls, [None])
        self.assertEqual(self.store.upserts, [("A1", a), ("A2", b)])
        self.assertEqual(self.sleep.calls, [])

    def test_upsert_receives_the_order_dict_itself(self):
        a = order("A17")
        client = FakeClient({None: [page([a])]})

        sync_orders(client, self.store, sleep=self.sleep)

        order_id, stored = self.store.upserts[0]
        self.assertEqual(order_id, "A17")
        self.assertIs(stored, a)

    def test_follows_cursors_across_pages_in_order(self):
        a, b, c = order("A1"), order("A2"), order("A3")
        client = FakeClient({
            None: [page([a], "c2")],
            "c2": [page([b], "c3")],
            "c3": [page([c], None)],
        })

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(client.calls, [None, "c2", "c3"])
        self.assertEqual(self.store.upserts, [("A1", a), ("A2", b), ("A3", c)])
        self.assertEqual(result, {"fetched": 3, "stored": 3, "skipped": 0})

    def test_empty_result(self):
        client = FakeClient({None: [page([])]})

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(result, {"fetched": 0, "stored": 0, "skipped": 0})
        self.assertEqual(self.store.upserts, [])

    def test_empty_page_in_the_middle_does_not_stop_paging(self):
        a = order("A1")
        client = FakeClient({
            None: [page([], "c2")],
            "c2": [page([a], None)],
        })

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(client.calls, [None, "c2"])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})


class SyncOrdersSkippingTest(unittest.TestCase):
    def setUp(self):
        self.store = FakeStore()
        self.sleep = FakeSleep()

    def test_test_orders_are_skipped_and_counted(self):
        a = order("A1")
        t1 = order("T1", status="test")
        b = order("A2", status="refunded")
        t2 = order("T2", status="test")
        client = FakeClient({
            None: [page([a, t1], "c2")],
            "c2": [page([b, t2], None)],
        })

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(result, {"fetched": 4, "stored": 2, "skipped": 2})
        self.assertEqual(self.store.upserts, [("A1", a), ("A2", b)])

    def test_page_of_only_test_orders(self):
        client = FakeClient({None: [page([order("T1", "test"), order("T2", "test")])]})

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(result, {"fetched": 2, "stored": 0, "skipped": 2})
        self.assertEqual(self.store.upserts, [])


class SyncOrdersRetryTest(unittest.TestCase):
    def setUp(self):
        self.store = FakeStore()
        self.sleep = FakeSleep()

    def test_one_transient_failure_then_success(self):
        a = order("A1")
        client = FakeClient({None: [TransientError("boom"), page([a])]})

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(client.calls, [None, None])
        self.assertEqual(self.sleep.calls, [1])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})
        self.assertEqual(self.store.upserts, [("A1", a)])

    def test_two_transient_failures_then_success(self):
        client = FakeClient({
            None: [page([order("A1")], "c2")],
            "c2": [TransientError(), TransientError(), page([order("A2")])],
        })

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(client.calls, [None, "c2", "c2", "c2"])
        self.assertEqual(self.sleep.calls, [1, 2])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_three_failures_raise_sync_failed_with_cursor(self):
        client = FakeClient({
            None: [page([order("A1")], "c2")],
            "c2": [TransientError(), TransientError(), TransientError(), page([])],
        })

        with self.assertRaises(SyncFailed) as ctx:
            sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(ctx.exception.cursor, "c2")
        # Exactly three attempts, and no sleep after the last one.
        self.assertEqual(client.calls, [None, "c2", "c2", "c2"])
        self.assertEqual(self.sleep.calls, [1, 2])

    def test_sync_failed_on_first_page_has_cursor_none(self):
        client = FakeClient({None: [TransientError()] * 3})

        with self.assertRaises(SyncFailed) as ctx:
            sync_orders(client, self.store, sleep=self.sleep)

        self.assertIsNone(ctx.exception.cursor)
        self.assertEqual(client.calls, [None, None, None])
        self.assertEqual(self.store.upserts, [])

    def test_sync_failed_chains_the_last_transient_error(self):
        last = TransientError("third")
        client = FakeClient({None: [TransientError("first"), TransientError("second"), last]})

        with self.assertRaises(SyncFailed) as ctx:
            sync_orders(client, self.store, sleep=self.sleep)

        self.assertIs(ctx.exception.__cause__, last)

    def test_attempt_budget_is_per_page(self):
        client = FakeClient({
            None: [TransientError(), TransientError(), page([order("A1")], "c2")],
            "c2": [TransientError(), TransientError(), page([order("A2")], None)],
        })

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(client.calls, [None, None, None, "c2", "c2", "c2"])
        self.assertEqual(self.sleep.calls, [1, 2, 1, 2])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_non_transient_errors_are_not_retried(self):
        client = FakeClient({None: [ValueError("bad"), page([])]})

        with self.assertRaises(ValueError):
            sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(client.calls, [None])
        self.assertEqual(self.sleep.calls, [])

    def test_store_errors_propagate(self):
        class BrokenStore:
            def upsert(self, order_id, order):
                raise RuntimeError("disk full")

        client = FakeClient({None: [page([order("A1")])]})

        with self.assertRaises(RuntimeError):
            sync_orders(client, BrokenStore(), sleep=self.sleep)

        self.assertEqual(client.calls, [None])


class SyncOrdersInterfaceTest(unittest.TestCase):
    def test_default_sleep_is_time_sleep(self):
        default = inspect.signature(sync_orders).parameters["sleep"].default
        self.assertIs(default, time.sleep)

    def test_sync_failed_is_an_exception_with_cursor(self):
        err = SyncFailed("c9")
        self.assertIsInstance(err, Exception)
        self.assertEqual(err.cursor, "c9")


if __name__ == "__main__":
    unittest.main()
