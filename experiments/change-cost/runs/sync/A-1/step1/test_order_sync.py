import inspect
import time
import unittest

from order_sync import SyncFailed, TransientError, sync_orders


def page(orders, next_cursor=None):
    return {"orders": orders, "next_cursor": next_cursor}


def order(order_id, status="paid", total="12.00"):
    return {"id": order_id, "status": status, "total": total}


class FakeClient:
    """Scripted client: maps cursor -> list of outcomes, consumed in order.

    An outcome that is an exception instance is raised; anything else is
    returned as the page.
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


class SyncTestCase(unittest.TestCase):
    def run_sync(self, script):
        self.client = FakeClient(script)
        self.store = FakeStore()
        self.sleep = FakeSleep()
        return sync_orders(self.client, self.store, sleep=self.sleep)


class PaginationTests(SyncTestCase):
    def test_single_page_starts_with_none_cursor(self):
        a1 = order("A1")
        result = self.run_sync({None: [page([a1])]})

        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.store.upserts, [("A1", a1)])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})
        self.assertEqual(self.sleep.calls, [])

    def test_follows_next_cursor_until_none_in_order(self):
        a1, a2, a3, a4 = order("A1"), order("A2"), order("A3"), order("A4")
        result = self.run_sync({
            None: [page([a1, a2], "c2")],
            "c2": [page([a3], "c3")],
            "c3": [page([a4], None)],
        })

        self.assertEqual(self.client.calls, [None, "c2", "c3"])
        self.assertEqual(
            self.store.upserts,
            [("A1", a1), ("A2", a2), ("A3", a3), ("A4", a4)],
        )
        self.assertEqual(result, {"fetched": 4, "stored": 4, "skipped": 0})

    def test_empty_result(self):
        result = self.run_sync({None: [page([])]})

        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.store.upserts, [])
        self.assertEqual(result, {"fetched": 0, "stored": 0, "skipped": 0})

    def test_empty_page_in_the_middle_does_not_stop_sync(self):
        a1, a2 = order("A1"), order("A2")
        result = self.run_sync({
            None: [page([a1], "c2")],
            "c2": [page([], "c3")],
            "c3": [page([a2])],
        })

        self.assertEqual(self.client.calls, [None, "c2", "c3"])
        self.assertEqual(self.store.upserts, [("A1", a1), ("A2", a2)])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})


class FilteringTests(SyncTestCase):
    def test_test_orders_are_skipped_and_others_stored(self):
        a1 = order("A1", status="paid")
        t1 = order("T1", status="test")
        a2 = order("A2", status="refunded")
        t2 = order("T2", status="test")
        result = self.run_sync({
            None: [page([a1, t1], "c2")],
            "c2": [page([a2, t2])],
        })

        self.assertEqual(self.store.upserts, [("A1", a1), ("A2", a2)])
        self.assertEqual(result, {"fetched": 4, "stored": 2, "skipped": 2})

    def test_all_test_orders(self):
        result = self.run_sync({None: [page([order("T1", "test"), order("T2", "test")])]})

        self.assertEqual(self.store.upserts, [])
        self.assertEqual(result, {"fetched": 2, "stored": 0, "skipped": 2})

    def test_status_match_is_exact(self):
        upper = order("U1", status="TEST")
        prefixed = order("U2", status="testing")
        result = self.run_sync({None: [page([upper, prefixed])]})

        self.assertEqual(self.store.upserts, [("U1", upper), ("U2", prefixed)])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_upsert_receives_the_whole_order(self):
        a17 = {"id": "A17", "status": "paid", "total": "12.00", "extra": [1, 2]}
        self.run_sync({None: [page([a17])]})

        self.assertEqual(len(self.store.upserts), 1)
        order_id, saved = self.store.upserts[0]
        self.assertEqual(order_id, "A17")
        self.assertEqual(saved, {"id": "A17", "status": "paid", "total": "12.00", "extra": [1, 2]})


class RetryTests(SyncTestCase):
    def test_one_transient_failure_then_success(self):
        a1 = order("A1")
        result = self.run_sync({None: [TransientError("boom"), page([a1])]})

        self.assertEqual(self.client.calls, [None, None])
        self.assertEqual(self.sleep.calls, [1])
        self.assertEqual(self.store.upserts, [("A1", a1)])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_two_transient_failures_then_success(self):
        a1, a2 = order("A1"), order("A2")
        result = self.run_sync({
            None: [page([a1], "c2")],
            "c2": [TransientError(), TransientError(), page([a2])],
        })

        self.assertEqual(self.client.calls, [None, "c2", "c2", "c2"])
        self.assertEqual(self.sleep.calls, [1, 2])
        self.assertEqual(self.store.upserts, [("A1", a1), ("A2", a2)])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_attempts_are_counted_per_page(self):
        a1, a2 = order("A1"), order("A2")
        result = self.run_sync({
            None: [TransientError(), TransientError(), page([a1], "c2")],
            "c2": [TransientError(), TransientError(), page([a2])],
        })

        self.assertEqual(self.client.calls, [None] * 3 + ["c2"] * 3)
        self.assertEqual(self.sleep.calls, [1, 2, 1, 2])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_three_failures_raise_sync_failed_with_cursor(self):
        a1 = order("A1")
        third = TransientError("third")
        with self.assertRaises(SyncFailed) as ctx:
            self.run_sync({
                None: [page([a1], "c2")],
                "c2": [TransientError(), TransientError(), third, page([order("A2")])],
            })

        self.assertEqual(ctx.exception.cursor, "c2")
        self.assertIs(ctx.exception.__cause__, third)
        # Exactly three attempts at the failing cursor, no fourth.
        self.assertEqual(self.client.calls, [None, "c2", "c2", "c2"])
        # No sleep after the final failed attempt.
        self.assertEqual(self.sleep.calls, [1, 2])
        # Orders from pages before the failure were already saved.
        self.assertEqual(self.store.upserts, [("A1", a1)])

    def test_first_page_failure_reports_none_cursor(self):
        with self.assertRaises(SyncFailed) as ctx:
            self.run_sync({None: [TransientError()] * 3})

        self.assertIsNone(ctx.exception.cursor)
        self.assertEqual(self.client.calls, [None, None, None])
        self.assertEqual(self.sleep.calls, [1, 2])
        self.assertEqual(self.store.upserts, [])

    def test_non_transient_errors_propagate_without_retry(self):
        with self.assertRaises(ValueError):
            self.run_sync({None: [ValueError("bad")]})

        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.sleep.calls, [])

    def test_transient_error_subclass_is_retried(self):
        class Timeout(TransientError):
            pass

        a1 = order("A1")
        result = self.run_sync({None: [Timeout(), page([a1])]})

        self.assertEqual(self.sleep.calls, [1])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})


class InterfaceTests(unittest.TestCase):
    def test_sync_failed_is_an_exception_with_cursor(self):
        err = SyncFailed("c9")
        self.assertIsInstance(err, Exception)
        self.assertEqual(err.cursor, "c9")
        self.assertIn("c9", str(err))

    def test_transient_error_is_an_exception(self):
        self.assertTrue(issubclass(TransientError, Exception))

    def test_default_sleep_is_time_sleep(self):
        default = inspect.signature(sync_orders).parameters["sleep"].default
        self.assertIs(default, time.sleep)


if __name__ == "__main__":
    unittest.main()
