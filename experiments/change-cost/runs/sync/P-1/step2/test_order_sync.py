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


def counts(fetched=0, stored=0, skipped=0, unchanged=0, deleted=0):
    """The full result dict; explicit keywords so a typo is a TypeError."""
    return {
        "fetched": fetched,
        "stored": stored,
        "skipped": skipped,
        "unchanged": unchanged,
        "deleted": deleted,
    }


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
    """In-memory store whose ``get`` reflects earlier upserts and deletes.

    Like a real store it keeps copies, so ``get`` never returns the very
    object that was upserted and equality (not identity) is what's tested.

    ``calls`` logs every ``(method, order_id)`` in order, including a call
    that raises. ``upserts`` keeps ``(order_id, order)`` for each successful
    upsert. ``fail=(method, order_id, exc)`` makes that one call raise ``exc``.
    """

    def __init__(self, initial=None, fail=None):
        self.data = {k: dict(v) for k, v in (initial or {}).items()}
        self.calls = []
        self.upserts = []
        self._fail = fail

    def _record(self, method, order_id):
        self.calls.append((method, order_id))
        if self._fail is not None and self._fail[:2] == (method, order_id):
            raise self._fail[2]

    def get(self, order_id):
        self._record("get", order_id)
        found = self.data.get(order_id)
        return None if found is None else dict(found)

    def upsert(self, order_id, order):
        self._record("upsert", order_id)
        self.upserts.append((order_id, order))
        self.data[order_id] = dict(order)

    def delete(self, order_id):
        # Deleting a missing id is a no-op here; the spec doesn't say otherwise.
        self._record("delete", order_id)
        self.data.pop(order_id, None)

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

        self.assertEqual(result, counts(fetched=2, stored=2))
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
        self.assertEqual(result, counts(fetched=4, stored=4))

    def test_empty_pages_are_followed_and_counted_as_zero(self):
        client = FakeClient(page([], "c2"), page([order("A1")], "c3"), page([]))

        result = self.sync(client)

        self.assertEqual(client.cursors, [None, "c2", "c3"])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_no_orders_at_all(self):
        client = FakeClient(page([]))

        result = self.sync(client)

        self.assertEqual(result, counts())
        self.assertEqual(self.store.calls, [])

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
        self.assertEqual(result, counts(fetched=4, stored=2, skipped=2))

    def test_test_orders_touch_no_store_method_at_all(self):
        # Not even get(): skipped orders are not "about to be saved".
        client = FakeClient(page([order("T1", "test"), order("T2", "test")]))

        result = self.sync(client)

        self.assertEqual(result, counts(fetched=2, skipped=2))
        self.assertEqual(self.store.calls, [])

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
        self.assertEqual(result, counts(fetched=2, stored=2))

    def test_order_without_status_is_stored(self):
        client = FakeClient(page([{"id": "N1", "total": "1.00"}]))

        result = self.sync(client)

        self.assertEqual(self.store.ids, ["N1"])
        self.assertEqual(result, counts(fetched=1, stored=1))


class ChangeDetectionTests(SyncTestCase):
    def test_new_order_is_looked_up_then_upserted(self):
        client = FakeClient(page([order("A1")]))

        result = self.sync(client)

        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert", "A1")])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_equal_stored_order_is_not_upserted_and_counts_as_unchanged(self):
        # The stored copy is a distinct but equal dict, so equality is what
        # decides, not identity.
        store = FakeStore(initial={"A1": order("A1")})
        client = FakeClient(page([order("A1")]))

        result = self.sync(client, store)

        self.assertEqual(store.calls, [("get", "A1")])
        self.assertEqual(store.upserts, [])
        self.assertEqual(result, counts(fetched=1, unchanged=1))

    def test_any_difference_from_the_stored_order_means_upsert(self):
        incoming = order("A1", status="paid", total="12.00")
        variants = {
            "different status": order("A1", status="pending", total="12.00"),
            "different total": order("A1", status="paid", total="12.0"),
            "stored has an extra key": dict(incoming, note="x"),
            "stored lacks a key": {"id": "A1", "status": "paid"},
        }
        for label, existing in variants.items():
            with self.subTest(label):
                store = FakeStore(initial={"A1": existing})
                client = FakeClient(page([dict(incoming)]))

                result = sync_orders(client, store, sleep=self.sleep)

                self.assertEqual(store.calls, [("get", "A1"), ("upsert", "A1")])
                self.assertEqual(store.data["A1"], incoming)
                self.assertEqual(result, counts(fetched=1, stored=1))

    def test_get_and_upsert_receive_the_order_id(self):
        store = mock.Mock(name="store")
        store.get.return_value = None
        client = FakeClient(page([order("A17")]))

        self.sync(client, store)

        store.get.assert_called_once_with("A17")
        store.upsert.assert_called_once_with("A17", order("A17"))
        store.delete.assert_not_called()

    def test_repeated_id_in_one_sync_identical_copy_is_unchanged(self):
        # get() sees the earlier upsert, so the second copy is a no-op.
        client = FakeClient(page([order("A1")], "c2"), page([order("A1")]))

        result = self.sync(client)

        self.assertEqual(self.store.ids, ["A1"])
        self.assertEqual(result, counts(fetched=2, stored=1, unchanged=1))

    def test_repeated_id_in_one_sync_changed_copy_is_upserted_again(self):
        client = FakeClient(
            page([order("A1", status="pending"), order("A1", status="paid")])
        )

        result = self.sync(client)

        self.assertEqual(self.store.ids, ["A1", "A1"])
        self.assertEqual(self.store.data["A1"]["status"], "paid")
        self.assertEqual(result, counts(fetched=2, stored=2))

    def test_test_order_is_skipped_even_if_an_equal_one_is_stored(self):
        store = FakeStore(initial={"T1": order("T1", "test")})
        client = FakeClient(page([order("T1", "test")]))

        result = self.sync(client, store)

        self.assertEqual(store.calls, [])
        self.assertEqual(result, counts(fetched=1, skipped=1))


class CancellationTests(SyncTestCase):
    def test_cancelled_order_is_deleted_and_never_saved(self):
        store = FakeStore(initial={"C1": order("C1", "paid")})
        client = FakeClient(page([order("C1", "cancelled")]))

        result = self.sync(client, store)

        # Only delete: no get, no upsert.
        self.assertEqual(store.calls, [("delete", "C1")])
        self.assertNotIn("C1", store.data)
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancelled_order_absent_from_store_is_still_deleted_and_counted(self):
        client = FakeClient(page([order("C1", "cancelled")]))

        result = self.sync(client)

        self.assertEqual(self.store.calls, [("delete", "C1")])
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancellation_later_in_the_sync_removes_an_order_saved_earlier(self):
        client = FakeClient(
            page([order("A1", "paid")], "c2"),
            page([order("A1", "cancelled")]),
        )

        result = self.sync(client)

        self.assertEqual(
            self.store.calls,
            [("get", "A1"), ("upsert", "A1"), ("delete", "A1")],
        )
        self.assertEqual(self.store.data, {})
        self.assertEqual(result, counts(fetched=2, stored=1, deleted=1))

    def test_cancelled_status_match_is_exact(self):
        lookalikes = ["canceled", "Cancelled", "CANCELLED", "cancelled "]
        client = FakeClient(
            page([order(f"X{i}", s) for i, s in enumerate(lookalikes)])
        )

        result = self.sync(client)

        self.assertNotIn("delete", [method for method, _ in self.store.calls])
        self.assertEqual(self.store.ids, ["X0", "X1", "X2", "X3"])
        self.assertEqual(result, counts(fetched=4, stored=4))

    def test_every_order_lands_in_exactly_one_bucket(self):
        store = FakeStore(initial={
            "SAME": order("SAME"),
            "CHG": order("CHG", total="1.00"),
            "GONE": order("GONE"),
        })
        client = FakeClient(
            page([order("NEW"), order("SAME"), order("T1", "test")], "c2"),
            page([order("CHG", total="2.00"), order("GONE", "cancelled")]),
        )

        result = self.sync(client, store)

        self.assertEqual(
            result,
            counts(fetched=5, stored=2, skipped=1, unchanged=1, deleted=1),
        )
        self.assertEqual(
            result["fetched"],
            sum(v for k, v in result.items() if k != "fetched"),
        )
        self.assertEqual(store.ids, ["NEW", "CHG"])
        self.assertEqual(sorted(store.data), ["CHG", "NEW", "SAME"])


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
        self.assertEqual(result, counts(fetched=2, stored=2))

    def test_two_transient_failures_sleep_1_then_2_then_succeed(self):
        client = FakeClient(
            TransientError("one"),
            TransientError("two"),
            page([order("A1")]),
        )

        result = self.sync(client)

        self.assertEqual(client.cursors, [None, None, None])
        self.assertEqual(self.sleep.call_args_list, [mock.call(1), mock.call(2)])
        self.assertEqual(result, counts(fetched=1, stored=1))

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
        self.assertEqual(self.store.calls, [])

    def test_pages_before_the_failure_are_already_applied(self):
        store = FakeStore(initial={"C1": order("C1")})
        client = FakeClient(
            page([order("A1"), order("A2")], "c2"),
            page([order("A3"), order("C1", "cancelled")], "c3"),
            TransientError(), TransientError(), TransientError(),
        )

        with self.assertRaises(SyncFailed) as ctx:
            self.sync(client, store)

        self.assertEqual(ctx.exception.cursor, "c3")
        self.assertEqual(store.ids, ["A1", "A2", "A3"])
        self.assertNotIn("C1", store.data)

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
        self.assertEqual(result, counts(fetched=2, stored=2))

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

    def test_store_errors_propagate_and_are_not_retried(self):
        orders = [order("A1"), order("A2"), order("C1", "cancelled"), order("A3")]
        # failing call -> store calls made up to and including the failure
        cases = {
            ("get", "A2"): [("get", "A1"), ("upsert", "A1"), ("get", "A2")],
            ("upsert", "A2"): [("get", "A1"), ("upsert", "A1"),
                               ("get", "A2"), ("upsert", "A2")],
            ("delete", "C1"): [("get", "A1"), ("upsert", "A1"),
                               ("get", "A2"), ("upsert", "A2"),
                               ("delete", "C1")],
        }
        for (method, order_id), expected_calls in cases.items():
            with self.subTest(failing=method):
                boom = OSError(f"{method} failed")
                store = FakeStore(fail=(method, order_id, boom))
                client = FakeClient(page([dict(o) for o in orders]))
                sleep = mock.Mock(name="sleep")

                with self.assertRaises(OSError) as ctx:
                    sync_orders(client, store, sleep=sleep)

                self.assertIs(ctx.exception, boom)
                # Stops at the failing call: no retry, A3 never reached.
                self.assertEqual(store.calls, expected_calls)
                self.assertEqual(client.cursors, [None])
                sleep.assert_not_called()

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

    def test_result_has_exactly_the_five_count_keys(self):
        result = sync_orders(FakeClient(page([])), FakeStore(), sleep=mock.Mock())

        self.assertEqual(
            set(result), {"fetched", "stored", "skipped", "unchanged", "deleted"}
        )


if __name__ == "__main__":
    unittest.main()
