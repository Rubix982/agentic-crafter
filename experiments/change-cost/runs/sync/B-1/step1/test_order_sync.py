import inspect
import time
import unittest

from order_sync import SyncFailed, TransientError, sync_orders


def order(order_id, status="paid", total="12.00"):
    return {"id": order_id, "status": status, "total": total}


def page(orders, next_cursor=None):
    return {"orders": orders, "next_cursor": next_cursor}


class FakeClient:
    """Answers list_orders from a script: cursor -> responses, used in turn.

    A response is a page dict to return or an exception to raise. Asking for
    a cursor that is not scripted, or once too often, fails the test.
    """

    def __init__(self, script):
        self.script = {cursor: list(responses) for cursor, responses in script.items()}
        self.calls = []

    def list_orders(self, cursor):
        self.calls.append(cursor)
        response = self.script[cursor].pop(0)
        if isinstance(response, Exception):
            raise response
        return response


class FakeStore:
    def __init__(self):
        self.upserts = []

    def upsert(self, order_id, order):
        self.upserts.append((order_id, order))


class SyncTestCase(unittest.TestCase):
    def sync(self, script):
        """Run sync_orders against fakes; sleeps are recorded, never performed."""
        self.client = FakeClient(script)
        self.store = FakeStore()
        self.sleeps = []
        return sync_orders(self.client, self.store, sleep=self.sleeps.append)


class PagingAndFilteringTest(SyncTestCase):
    def test_single_page_stores_real_orders_and_skips_test_orders(self):
        a, t, b = order("A1"), order("T1", status="test"), order("B2", status="shipped")

        result = self.sync({None: [page([a, t, b])]})

        self.assertEqual(result, {"fetched": 3, "stored": 2, "skipped": 1})
        self.assertEqual(self.store.upserts, [("A1", a), ("B2", b)])
        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.sleeps, [])

    def test_upsert_receives_the_order_exactly_as_received(self):
        a = order("A1")

        self.sync({None: [page([a])]})

        self.assertIs(self.store.upserts[0][1], a)

    def test_follows_cursors_in_order_until_next_cursor_is_none(self):
        a, b, c = order("A"), order("B", status="test"), order("C")

        result = self.sync({
            None: [page([a], "c1")],
            "c1": [page([b], "c2")],
            "c2": [page([c])],
        })

        self.assertEqual(self.client.calls, [None, "c1", "c2"])
        self.assertEqual(self.store.upserts, [("A", a), ("C", c)])
        self.assertEqual(result, {"fetched": 3, "stored": 2, "skipped": 1})

    def test_empty_pages_are_followed_and_counted_as_nothing(self):
        a = order("A")

        result = self.sync({
            None: [page([], "c1")],
            "c1": [page([a], "c2")],
            "c2": [page([])],
        })

        self.assertEqual(self.client.calls, [None, "c1", "c2"])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_no_orders_at_all(self):
        result = self.sync({None: [page([])]})

        self.assertEqual(result, {"fetched": 0, "stored": 0, "skipped": 0})
        self.assertEqual(self.store.upserts, [])

    def test_only_status_test_is_skipped(self):
        orders = [
            order("1", status="Test"),
            order("2", status="testing"),
            order("3", status="test"),
        ]
        no_status = {"id": "4", "total": "1.00"}

        result = self.sync({None: [page(orders + [no_status])]})

        self.assertEqual([oid for oid, _ in self.store.upserts], ["1", "2", "4"])
        self.assertEqual(result, {"fetched": 4, "stored": 3, "skipped": 1})

    def test_order_without_id_stops_sync_before_its_page_is_written(self):
        script = {None: [page([order("A"), {"status": "paid"}, order("B")])]}

        with self.assertRaises(KeyError):
            self.sync(script)

        self.assertEqual(self.store.upserts, [])


class RetryTest(SyncTestCase):
    def test_one_transient_failure_retries_same_cursor_after_sleeping_1(self):
        a = order("A")

        result = self.sync({None: [TransientError(), page([a])]})

        self.assertEqual(self.client.calls, [None, None])
        self.assertEqual(self.sleeps, [1])
        self.assertEqual(self.store.upserts, [("A", a)])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_two_transient_failures_sleep_1_then_2_and_third_attempt_succeeds(self):
        result = self.sync({
            None: [page([order("A")], "c1")],
            "c1": [TransientError(), TransientError(), page([order("B")])],
        })

        self.assertEqual(self.client.calls, [None, "c1", "c1", "c1"])
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_attempts_are_counted_per_page(self):
        result = self.sync({
            None: [TransientError(), TransientError(), page([order("A")], "c1")],
            "c1": [TransientError(), TransientError(), page([order("B")])],
        })

        self.assertEqual(self.client.calls, [None] * 3 + ["c1"] * 3)
        self.assertEqual(self.sleeps, [1, 2, 1, 2])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_three_failures_on_first_page_raise_sync_failed_with_cursor_none(self):
        last = TransientError("third")

        with self.assertRaises(SyncFailed) as caught:
            self.sync({None: [TransientError(), TransientError(), last]})

        self.assertIsNone(caught.exception.cursor)
        self.assertIs(caught.exception.__cause__, last)
        self.assertEqual(self.client.calls, [None, None, None])
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(self.store.upserts, [])

    def test_three_failures_on_later_page_report_that_cursor_and_keep_earlier_pages(self):
        a = order("A")

        with self.assertRaises(SyncFailed) as caught:
            self.sync({
                None: [page([a], "c1")],
                "c1": [TransientError(), TransientError(), TransientError()],
            })

        self.assertEqual(caught.exception.cursor, "c1")
        self.assertEqual(self.client.calls, [None, "c1", "c1", "c1"])
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(self.store.upserts, [("A", a)])

    def test_other_errors_are_not_retried(self):
        with self.assertRaises(ValueError):
            self.sync({None: [ValueError("bad request")]})

        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.sleeps, [])


class InterfaceTest(unittest.TestCase):
    def test_sleep_defaults_to_time_sleep(self):
        default = inspect.signature(sync_orders).parameters["sleep"].default
        self.assertIs(default, time.sleep)

    def test_sync_failed_carries_cursor_and_is_an_exception(self):
        error = SyncFailed("c9")
        self.assertIsInstance(error, Exception)
        self.assertEqual(error.cursor, "c9")
        self.assertIn("c9", str(error))


if __name__ == "__main__":
    unittest.main()
