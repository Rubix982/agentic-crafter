"""Unit tests for order_sync. No network access and no real sleeping."""

import inspect
import time
import unittest
from unittest import mock

from order_sync import SyncFailed, TransientError, sync_orders


def page(orders, next_cursor=None):
    return {"orders": orders, "next_cursor": next_cursor}


def order(order_id, status="paid", total="12.00"):
    return {"id": order_id, "status": status, "total": total}


class FakeClient:
    """Plays back a script of responses, one per call to list_orders.

    Each script item is either a page dict (returned) or an exception
    instance (raised). Every cursor received is recorded in ``cursors``.
    """

    def __init__(self, *script):
        self._script = list(script)
        self.cursors = []

    def list_orders(self, cursor):
        self.cursors.append(cursor)
        if not self._script:
            raise AssertionError(f"unexpected extra call with cursor {cursor!r}")
        outcome = self._script.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome


class FakeStore:
    def __init__(self, fail_on=None, error=None):
        self.upserts = []
        self._fail_on = fail_on
        self._error = error

    def upsert(self, order_id, order):
        if order_id == self._fail_on:
            raise self._error
        self.upserts.append((order_id, order))

    @property
    def ids(self):
        return [order_id for order_id, _ in self.upserts]


class SyncTestCase(unittest.TestCase):
    def setUp(self):
        # Every test injects this; the real time.sleep is never used.
        self.sleep = mock.Mock(name="sleep")
        self.store = FakeStore()

    def sync(self, client, store=None):
        return sync_orders(client, store or self.store, sleep=self.sleep)


class PaginationTests(SyncTestCase):
    def test_single_page_stores_all_orders(self):
        client = FakeClient(page([order("A1"), order("A2")]))

        result = self.sync(client)

        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})
        self.assertEqual(client.cursors, [None])
        self.assertEqual(self.store.ids, ["A1", "A2"])
        self.sleep.assert_not_called()

    def test_follows_next_cursor_through_every_page_in_order(self):
        client = FakeClient(
            page([order("A1")], "c2"),
            page([order("A2"), order("A3")], "c3"),
            page([order("A4")], None),
        )

        result = self.sync(client)

        self.assertEqual(client.cursors, [None, "c2", "c3"])
        self.assertEqual(self.store.ids, ["A1", "A2", "A3", "A4"])
        self.assertEqual(result, {"fetched": 4, "stored": 4, "skipped": 0})

    def test_empty_pages_are_followed_and_counted_as_zero(self):
        client = FakeClient(page([], "c2"), page([order("A1")], "c3"), page([]))

        result = self.sync(client)

        self.assertEqual(client.cursors, [None, "c2", "c3"])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_no_orders_at_all(self):
        client = FakeClient(page([]))

        result = self.sync(client)

        self.assertEqual(result, {"fetched": 0, "stored": 0, "skipped": 0})
        self.assertEqual(self.store.upserts, [])

    def test_only_none_ends_pagination_empty_string_is_a_cursor(self):
        client = FakeClient(page([order("A1")], ""), page([order("A2")], None))

        self.sync(client)

        self.assertEqual(client.cursors, [None, ""])
        self.assertEqual(self.store.ids, ["A1", "A2"])


class FilteringAndStoringTests(SyncTestCase):
    def test_test_orders_are_skipped_and_counted(self):
        client = FakeClient(
            page([order("A1"), order("T1", status="test")], "c2"),
            page([order("T2", status="test"), order("A2", status="refunded")]),
        )

        result = self.sync(client)

        self.assertEqual(self.store.ids, ["A1", "A2"])
        self.assertEqual(result, {"fetched": 4, "stored": 2, "skipped": 2})

    def test_all_test_orders(self):
        client = FakeClient(page([order("T1", "test"), order("T2", "test")]))

        result = self.sync(client)

        self.assertEqual(result, {"fetched": 2, "stored": 0, "skipped": 2})
        self.assertEqual(self.store.upserts, [])

    def test_upsert_receives_id_and_the_full_order_dict(self):
        original = order("A17", status="paid", total="12.00")
        client = FakeClient(page([original]))

        self.sync(client)

        self.assertEqual(len(self.store.upserts), 1)
        order_id, saved = self.store.upserts[0]
        self.assertEqual(order_id, "A17")
        self.assertIs(saved, original)
        self.assertEqual(saved, {"id": "A17", "status": "paid", "total": "12.00"})

    def test_status_match_is_exact(self):
        client = FakeClient(
            page([order("U1", status="TEST"), order("U2", status="testing")])
        )

        result = self.sync(client)

        self.assertEqual(self.store.ids, ["U1", "U2"])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_order_without_status_is_stored(self):
        client = FakeClient(page([{"id": "N1", "total": "1.00"}]))

        result = self.sync(client)

        self.assertEqual(self.store.ids, ["N1"])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})


class RetryTests(SyncTestCase):
    def test_one_transient_failure_retries_same_cursor_after_sleep_1(self):
        client = FakeClient(
            page([order("A1")], "c2"),
            TransientError("blip"),
            page([order("A2")]),
        )

        result = self.sync(client)

        self.assertEqual(client.cursors, [None, "c2", "c2"])
        self.assertEqual(self.sleep.call_args_list, [mock.call(1)])
        self.assertEqual(self.store.ids, ["A1", "A2"])
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_two_transient_failures_sleep_1_then_2_then_succeed(self):
        client = FakeClient(
            TransientError("one"),
            TransientError("two"),
            page([order("A1")]),
        )

        result = self.sync(client)

        self.assertEqual(client.cursors, [None, None, None])
        self.assertEqual(self.sleep.call_args_list, [mock.call(1), mock.call(2)])
        self.assertEqual(result, {"fetched": 1, "stored": 1, "skipped": 0})

    def test_three_failures_raise_sync_failed_with_the_failing_cursor(self):
        last = TransientError("three")
        client = FakeClient(
            page([order("A1")], "c2"),
            TransientError("one"),
            TransientError("two"),
            last,
        )

        with self.assertRaises(SyncFailed) as ctx:
            self.sync(client)

        self.assertEqual(ctx.exception.cursor, "c2")
        self.assertIs(ctx.exception.__cause__, last)
        self.assertIn("c2", str(ctx.exception))
        # Exactly 3 attempts on the failing page, and no sleep after the last.
        self.assertEqual(client.cursors, [None, "c2", "c2", "c2"])
        self.assertEqual(self.sleep.call_args_list, [mock.call(1), mock.call(2)])

    def test_failure_on_first_page_reports_cursor_none(self):
        client = FakeClient(
            TransientError(), TransientError(), TransientError()
        )

        with self.assertRaises(SyncFailed) as ctx:
            self.sync(client)

        self.assertIsNone(ctx.exception.cursor)
        self.assertEqual(client.cursors, [None, None, None])
        self.assertEqual(self.store.upserts, [])

    def test_pages_before_the_failure_are_already_stored(self):
        client = FakeClient(
            page([order("A1"), order("A2")], "c2"),
            page([order("A3")], "c3"),
            TransientError(), TransientError(), TransientError(),
        )

        with self.assertRaises(SyncFailed) as ctx:
            self.sync(client)

        self.assertEqual(ctx.exception.cursor, "c3")
        self.assertEqual(self.store.ids, ["A1", "A2", "A3"])

    def test_attempt_budget_resets_for_each_page(self):
        client = FakeClient(
            TransientError(), TransientError(), page([order("A1")], "c2"),
            TransientError(), TransientError(), page([order("A2")]),
        )

        result = self.sync(client)

        self.assertEqual(client.cursors, [None] * 3 + ["c2"] * 3)
        self.assertEqual(
            self.sleep.call_args_list,
            [mock.call(1), mock.call(2), mock.call(1), mock.call(2)],
        )
        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0})

    def test_subclass_of_transient_error_is_retried(self):
        class Timeout(TransientError):
            pass

        client = FakeClient(Timeout(), page([order("A1")]))

        result = self.sync(client)

        self.assertEqual(client.cursors, [None, None])
        self.assertEqual(result["stored"], 1)

    def test_sync_failed_is_not_a_transient_error(self):
        self.assertFalse(issubclass(SyncFailed, TransientError))


class OtherErrorTests(SyncTestCase):
    def test_non_transient_client_error_propagates_without_retry(self):
        boom = ValueError("bad request")
        client = FakeClient(boom)

        with self.assertRaises(ValueError) as ctx:
            self.sync(client)

        self.assertIs(ctx.exception, boom)
        self.assertEqual(client.cursors, [None])
        self.sleep.assert_not_called()

    def test_store_error_propagates_and_is_not_retried(self):
        boom = OSError("disk full")
        store = FakeStore(fail_on="A2", error=boom)
        client = FakeClient(page([order("A1"), order("A2"), order("A3")]))

        with self.assertRaises(OSError) as ctx:
            self.sync(client, store)

        self.assertIs(ctx.exception, boom)
        self.assertEqual(store.ids, ["A1"])
        self.assertEqual(client.cursors, [None])
        self.sleep.assert_not_called()

    def test_page_missing_next_cursor_fails_loudly(self):
        client = FakeClient({"orders": [order("A1")]})

        with self.assertRaises(KeyError):
            self.sync(client)


class InterfaceTests(unittest.TestCase):
    def test_default_sleep_is_time_sleep(self):
        default = inspect.signature(sync_orders).parameters["sleep"].default
        self.assertIs(default, time.sleep)

    def test_sync_failed_exposes_cursor_attribute(self):
        self.assertEqual(SyncFailed("c9").cursor, "c9")


if __name__ == "__main__":
    unittest.main()
