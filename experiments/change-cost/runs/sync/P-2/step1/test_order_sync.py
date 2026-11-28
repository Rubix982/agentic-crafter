import inspect
import time
import unittest

from order_sync import SyncFailed, TransientError, sync_orders


class FakeClient:
    """Serves scripted outcomes per cursor, in order.

    ``script`` maps a cursor to a list of outcomes; each outcome is either a
    page dict to return or an exception instance to raise. Asking for an
    unscripted cursor (KeyError) or calling a cursor more often than scripted
    (IndexError) fails the test loudly.
    """

    def __init__(self, script):
        self._script = {cursor: list(outcomes) for cursor, outcomes in script.items()}
        self.calls = []

    def list_orders(self, cursor):
        self.calls.append(cursor)
        outcome = self._script[cursor].pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome


class FakeStore:
    def __init__(self):
        self.upserts = []

    def upsert(self, order_id, order):
        self.upserts.append((order_id, order))


def page(orders, next_cursor=None):
    return {"orders": orders, "next_cursor": next_cursor}


def order(order_id, status="paid", total="10.00"):
    return {"id": order_id, "status": status, "total": total}


class SyncOrdersTestBase(unittest.TestCase):
    def run_sync(self, script):
        self.client = FakeClient(script)
        self.store = FakeStore()
        self.sleeps = []
        return sync_orders(self.client, self.store, sleep=self.sleeps.append)

    def stored_ids(self):
        return [order_id for order_id, _ in self.store.upserts]


class PaginationTests(SyncOrdersTestBase):
    def test_single_page_stores_all_orders(self):
        result = self.run_sync({None: [page([order("A1"), order("A2")])]})

        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})
        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.stored_ids(), ["A1", "A2"])
        self.assertEqual(self.sleeps, [])

    def test_follows_next_cursor_through_every_page_in_order(self):
        result = self.run_sync({
            None: [page([order("A1")], next_cursor="c1")],
            "c1": [page([order("B1"), order("B2")], next_cursor="c2")],
            "c2": [page([order("C1")])],
        })

        self.assertEqual(self.client.calls, [None, "c1", "c2"])
        self.assertEqual(self.stored_ids(), ["A1", "B1", "B2", "C1"])
        self.assertEqual(result, {"fetched": 4, "stored": 4, "skipped": 0})
        self.assertEqual(self.sleeps, [])

    def test_empty_page_with_next_cursor_does_not_stop_sync(self):
        result = self.run_sync({
            None: [page([], next_cursor="c1")],
            "c1": [page([order("B1")])],
        })

        self.assertEqual(self.client.calls, [None, "c1"])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_no_orders_at_all(self):
        result = self.run_sync({None: [page([])]})

        self.assertEqual(result, {"fetched": 0, "stored": 0, "skipped": 0})
        self.assertEqual(self.store.upserts, [])

    def test_only_none_ends_pagination(self):
        # The spec says to continue until next_cursor is None; "" is a cursor.
        result = self.run_sync({
            None: [page([order("A1")], next_cursor="")],
            "": [page([order("B1")])],
        })

        self.assertEqual(self.client.calls, [None, ""])
        self.assertEqual(result["fetched"], 2)


class FilteringTests(SyncOrdersTestBase):
    def test_test_orders_are_skipped_and_others_stored(self):
        orders = [
            order("A1", status="paid"),
            order("A2", status="test"),
            order("A3", status="refunded"),
            order("A4", status="test"),
        ]
        result = self.run_sync({None: [page(orders)]})

        self.assertEqual(result, {"fetched": 4, "stored": 2, "skipped": 2})
        self.assertEqual(self.stored_ids(), ["A1", "A3"])

    def test_skipped_counts_span_pages(self):
        result = self.run_sync({
            None: [page([order("A1", status="test")], next_cursor="c1")],
            "c1": [page([order("B1"), order("B2", status="test")])],
        })

        self.assertEqual(result, {"fetched": 3, "stored": 1, "skipped": 2})

    def test_only_exact_status_test_is_skipped(self):
        orders = [
            order("A1", status="Test"),
            order("A2", status="testing"),
            {"id": "A3", "total": "1.00"},  # no status at all
        ]
        result = self.run_sync({None: [page(orders)]})

        self.assertEqual(result, {"fetched": 3, "stored": 3, "skipped": 0})

    def test_upsert_receives_id_and_the_order_unchanged(self):
        original = order("A17", status="paid", total="12.00")
        self.run_sync({None: [page([original])]})

        [(order_id, saved)] = self.store.upserts
        self.assertEqual(order_id, "A17")
        self.assertIs(saved, original)
        self.assertEqual(saved, {"id": "A17", "status": "paid", "total": "12.00"})


class RetryTests(SyncOrdersTestBase):
    def test_succeeds_on_second_attempt_after_sleeping_1(self):
        result = self.run_sync({
            None: [TransientError(), page([order("A1")])],
        })

        self.assertEqual(self.client.calls, [None, None])
        self.assertEqual(self.sleeps, [1])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_succeeds_on_third_attempt_after_sleeping_1_then_2(self):
        result = self.run_sync({
            None: [TransientError(), TransientError(), page([order("A1")])],
        })

        self.assertEqual(self.client.calls, [None, None, None])
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_retries_the_same_cursor_on_a_later_page(self):
        self.run_sync({
            None: [page([order("A1")], next_cursor="c1")],
            "c1": [TransientError(), page([order("B1")])],
        })

        self.assertEqual(self.client.calls, [None, "c1", "c1"])
        self.assertEqual(self.stored_ids(), ["A1", "B1"])

    def test_retry_budget_resets_for_each_page(self):
        result = self.run_sync({
            None: [TransientError(), TransientError(), page([order("A1")], "c1")],
            "c1": [TransientError(), TransientError(), page([order("B1")])],
        })

        self.assertEqual(self.sleeps, [1, 2, 1, 2])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_three_failures_raise_sync_failed_with_failing_cursor(self):
        last_error = TransientError("third")
        with self.assertRaises(SyncFailed) as ctx:
            self.run_sync({
                None: [page([order("A1")], next_cursor="c1")],
                "c1": [TransientError(), TransientError(), last_error],
            })

        self.assertEqual(ctx.exception.cursor, "c1")
        self.assertIs(ctx.exception.__cause__, last_error)
        self.assertEqual(self.client.calls, [None, "c1", "c1", "c1"])
        # No sleep after the third (final) failure.
        self.assertEqual(self.sleeps, [1, 2])

    def test_failure_on_first_page_reports_none_cursor(self):
        with self.assertRaises(SyncFailed) as ctx:
            self.run_sync({None: [TransientError()] * 3})

        self.assertIsNone(ctx.exception.cursor)
        self.assertEqual(self.client.calls, [None, None, None])
        self.assertEqual(self.store.upserts, [])

    def test_failure_stops_sync_and_keeps_earlier_pages_stored(self):
        with self.assertRaises(SyncFailed):
            self.run_sync({
                None: [page([order("A1")], next_cursor="c1")],
                "c1": [TransientError()] * 3,
                "c2": [page([order("C1")])],
            })

        self.assertEqual(self.stored_ids(), ["A1"])
        self.assertNotIn("c2", self.client.calls)

    def test_other_errors_are_not_retried(self):
        boom = ValueError("bad response")
        with self.assertRaises(ValueError) as ctx:
            self.run_sync({None: [boom]})

        self.assertIs(ctx.exception, boom)
        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.sleeps, [])

    def test_sync_failed_is_an_exception(self):
        self.assertTrue(issubclass(SyncFailed, Exception))
        self.assertTrue(issubclass(TransientError, Exception))


class DefaultSleepTests(unittest.TestCase):
    def test_default_sleep_is_time_sleep(self):
        default = inspect.signature(sync_orders).parameters["sleep"].default
        self.assertIs(default, time.sleep)


if __name__ == "__main__":
    unittest.main()
