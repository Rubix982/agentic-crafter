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


def counts(fetched=0, stored=0, skipped=0, unchanged=0, deleted=0, duplicates=0):
    """The full result dict; explicit keywords so a typo is a TypeError."""
    return {
        "fetched": fetched,
        "stored": stored,
        "skipped": skipped,
        "unchanged": unchanged,
        "deleted": deleted,
        "duplicates": duplicates,
    }


class FakeClient:
    """Plays back a script of responses, one per call to list_orders.

    Each script item is either a page dict (returned) or an exception
    instance (raised). Every cursor received is recorded in ``cursors``.
    Passing ``log=store.calls`` also records ``("list_orders", cursor)`` in
    the store's call log, so fetches and store calls can be ordered.
    """

    def __init__(self, *script, log=None):
        self._script = list(script)
        self.cursors = []
        self._log = log

    def list_orders(self, cursor):
        self.cursors.append(cursor)
        if self._log is not None:
            self._log.append(("list_orders", cursor))
        if not self._script:
            raise AssertionError(f"unexpected extra call with cursor {cursor!r}")
        outcome = self._script.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome


class FakeStore:
    """In-memory store whose ``get`` reflects earlier saves and deletes.

    Like a real store it keeps copies, so ``get`` never returns the very
    object that was saved and equality (not identity) is what's tested.

    ``calls`` logs every call in order as ``(method, arg)``, including a call
    that raises: ``arg`` is the order id for ``get`` / ``delete`` and the
    tuple of ids for ``upsert_many``. ``batches`` keeps the ``items`` argument
    of each successful ``upsert_many``, as received. ``fail=(method, arg,
    exc)`` makes the call logged as ``(method, arg)`` raise ``exc``.
    ``upsert`` is no longer to be used, so calling it fails the test.
    """

    def __init__(self, initial=None, fail=None):
        self.data = {k: dict(v) for k, v in (initial or {}).items()}
        self.calls = []
        self.batches = []
        self._fail = fail

    def _record(self, method, arg):
        self.calls.append((method, arg))
        if self._fail is not None and self._fail[:2] == (method, arg):
            raise self._fail[2]

    def get(self, order_id):
        self._record("get", order_id)
        found = self.data.get(order_id)
        return None if found is None else dict(found)

    def upsert(self, order_id, order):
        raise AssertionError(f"upsert({order_id!r}) called; use upsert_many")

    def upsert_many(self, items):
        self._record("upsert_many", tuple(order_id for order_id, _ in items))
        self.batches.append(items)
        for order_id, order in items:
            self.data[order_id] = dict(order)

    def delete(self, order_id):
        # Deleting a missing id is a no-op here; the spec doesn't say otherwise.
        self._record("delete", order_id)
        self.data.pop(order_id, None)

    @property
    def upserts(self):
        """Every saved ``(order_id, order)`` pair, across all batches."""
        return [item for batch in self.batches for item in batch]

    @property
    def ids(self):
        return [order_id for order_id, _ in self.upserts]

    @property
    def batch_ids(self):
        """The ids of each ``upsert_many`` call, one list per call."""
        return [[order_id for order_id, _ in batch] for batch in self.batches]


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
        self.assertEqual(self.store.batch_ids, [["A1", "A2"]])
        self.sleep.assert_not_called()

    def test_follows_next_cursor_through_every_page_in_order(self):
        client = FakeClient(
            page([order("A1")], "c2"),
            page([order("A2"), order("A3")], "c3"),
            page([order("A4")], None),
        )

        result = self.sync(client)

        self.assertEqual(client.cursors, [None, "c2", "c3"])
        # One upsert_many per page, in page order.
        self.assertEqual(self.store.batch_ids, [["A1"], ["A2", "A3"], ["A4"]])
        self.assertEqual(result, counts(fetched=4, stored=4))

    def test_each_page_is_saved_before_the_next_page_is_fetched(self):
        client = FakeClient(
            page([order("A1"), order("A2")], "c2"),
            page([order("A3")]),
            log=self.store.calls,
        )

        self.sync(client)

        self.assertEqual(
            self.store.calls,
            [
                ("list_orders", None),
                ("get", "A1"), ("get", "A2"), ("upsert_many", ("A1", "A2")),
                ("list_orders", "c2"),
                ("get", "A3"), ("upsert_many", ("A3",)),
            ],
        )

    def test_empty_pages_are_followed_and_counted_as_zero(self):
        client = FakeClient(page([], "c2"), page([order("A1")], "c3"), page([]))

        result = self.sync(client)

        self.assertEqual(client.cursors, [None, "c2", "c3"])
        # Empty pages have nothing to save, so they get no upsert_many call.
        self.assertEqual(self.store.batch_ids, [["A1"]])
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

        self.assertEqual(self.store.batch_ids, [["A1"], ["A2"]])
        self.assertEqual(result, counts(fetched=4, stored=2, skipped=2))

    def test_test_orders_touch_no_store_method_at_all(self):
        # Not even get(): skipped orders are not "about to be saved".
        client = FakeClient(page([order("T1", "test"), order("T2", "test")]))

        result = self.sync(client)

        self.assertEqual(result, counts(fetched=2, skipped=2))
        self.assertEqual(self.store.calls, [])

    def test_upsert_many_receives_a_list_of_id_and_full_order_pairs(self):
        first = order("A17", status="paid", total="12.00")
        second = order("A18", status="shipped", total="3.50")
        client = FakeClient(page([first, second]))

        self.sync(client)

        self.assertEqual(len(self.store.batches), 1)
        items = self.store.batches[0]
        self.assertIs(type(items), list)
        self.assertEqual(items, [("A17", first), ("A18", second)])
        self.assertTrue(all(type(item) is tuple for item in items))
        # The orders are passed through as received, not copied or rebuilt.
        self.assertIs(items[0][1], first)
        self.assertIs(items[1][1], second)
        self.assertEqual(
            items[0][1], {"id": "A17", "status": "paid", "total": "12.00"}
        )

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

        self.assertEqual(
            self.store.calls, [("get", "A1"), ("upsert_many", ("A1",))]
        )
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

                self.assertEqual(
                    store.calls, [("get", "A1"), ("upsert_many", ("A1",))]
                )
                self.assertEqual(store.data["A1"], incoming)
                self.assertEqual(result, counts(fetched=1, stored=1))

    def test_get_and_upsert_many_receive_the_order_id(self):
        store = mock.Mock(name="store")
        store.get.return_value = None
        client = FakeClient(page([order("A17")]))

        self.sync(client, store)

        store.get.assert_called_once_with("A17")
        store.upsert_many.assert_called_once_with([("A17", order("A17"))])
        store.upsert.assert_not_called()
        store.delete.assert_not_called()

    def test_lookups_happen_per_order_and_the_page_batch_comes_last(self):
        store = FakeStore(initial={"U1": order("U1")})
        a3, a2 = order("A3"), order("A2")
        client = FakeClient(page([
            a3, order("U1"), order("C1", "cancelled"), order("T1", "test"), a2,
        ]))

        result = self.sync(client, store)

        self.assertEqual(
            store.calls,
            [
                ("get", "A3"), ("get", "U1"), ("delete", "C1"), ("get", "A2"),
                ("upsert_many", ("A3", "A2")),
            ],
        )
        # Only the orders to save, in the order they appear on the page.
        self.assertEqual(store.batches, [[("A3", a3), ("A2", a2)]])
        self.assertEqual(
            result,
            counts(fetched=5, stored=2, skipped=1, unchanged=1, deleted=1),
        )

    def test_page_with_nothing_to_save_makes_no_upsert_many_call(self):
        store = FakeStore(initial={"U1": order("U1")})
        client = FakeClient(
            page([order("A1")], "c2"),
            page([order("U1"), order("C1", "cancelled"), order("T1", "test")]),
        )

        result = self.sync(client, store)

        self.assertEqual(store.batch_ids, [["A1"]])
        self.assertEqual(
            [method for method, _ in store.calls].count("upsert_many"), 1
        )
        self.assertEqual(
            result,
            counts(fetched=4, stored=1, skipped=1, unchanged=1, deleted=1),
        )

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
            page([
                order("CHG", total="2.00"),
                order("GONE", "cancelled"),
                order("NEW", total="9.99"),
            ]),
        )

        result = self.sync(client, store)

        self.assertEqual(
            result,
            counts(fetched=6, stored=2, skipped=1, unchanged=1, deleted=1,
                   duplicates=1),
        )
        self.assertEqual(
            result["fetched"],
            sum(v for k, v in result.items() if k != "fetched"),
        )
        self.assertEqual(store.batch_ids, [["NEW"], ["CHG"]])
        self.assertEqual(sorted(store.data), ["CHG", "NEW", "SAME"])
        self.assertEqual(store.data["NEW"]["total"], "12.00")


class DuplicateTests(SyncTestCase):
    def test_id_repeated_on_a_later_page_is_only_counted(self):
        client = FakeClient(
            page([order("A1")], "c2"),
            page([order("A1"), order("A2")]),
        )

        result = self.sync(client)

        # The second A1 makes no store call at all, not even get().
        self.assertEqual(
            self.store.calls,
            [
                ("get", "A1"), ("upsert_many", ("A1",)),
                ("get", "A2"), ("upsert_many", ("A2",)),
            ],
        )
        self.assertEqual(result, counts(fetched=3, stored=2, duplicates=1))

    def test_first_occurrence_wins_even_if_a_later_copy_differs(self):
        client = FakeClient(
            page([order("A1", status="pending")], "c2"),
            page([order("A1", status="paid", total="99.00")]),
        )

        result = self.sync(client)

        self.assertEqual(self.store.ids, ["A1"])
        self.assertEqual(self.store.data["A1"], order("A1", status="pending"))
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_id_repeated_within_one_page_is_saved_once(self):
        first, other = order("A1", status="pending"), order("A2")
        client = FakeClient(page([first, other, order("A1", status="paid")]))

        result = self.sync(client)

        self.assertEqual(
            self.store.calls,
            [("get", "A1"), ("get", "A2"), ("upsert_many", ("A1", "A2"))],
        )
        self.assertEqual(self.store.batches, [[("A1", first), ("A2", other)]])
        self.assertEqual(result, counts(fetched=3, stored=2, duplicates=1))

    def test_first_occurrence_claims_the_id_whatever_its_outcome(self):
        # Unchanged, skipped and deleted first copies all use up the id, so
        # later copies are ignored even when they would otherwise be saved.
        store = FakeStore(initial={"U1": order("U1")})
        client = FakeClient(
            page([order("U1"), order("T1", "test"), order("C1", "cancelled")],
                 "c2"),
            page([order("U1", total="99.00"), order("T1"), order("C1")]),
        )

        result = self.sync(client, store)

        self.assertEqual(store.calls, [("get", "U1"), ("delete", "C1")])
        self.assertEqual(store.batches, [])
        self.assertEqual(store.data, {"U1": order("U1")})
        self.assertEqual(
            result,
            counts(fetched=6, skipped=1, unchanged=1, deleted=1, duplicates=3),
        )

    def test_later_cancelled_copy_does_not_delete_the_saved_order(self):
        client = FakeClient(
            page([order("A1", "paid")], "c2"),
            page([order("A1", "cancelled")]),
        )

        result = self.sync(client)

        self.assertEqual(
            self.store.calls, [("get", "A1"), ("upsert_many", ("A1",))]
        )
        self.assertEqual(self.store.data, {"A1": order("A1", "paid")})
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_later_test_copy_is_a_duplicate_not_a_skip(self):
        client = FakeClient(
            page([order("A1")], "c2"),
            page([order("A1", "test")]),
        )

        result = self.sync(client)

        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_page_of_only_duplicates_makes_no_store_calls(self):
        client = FakeClient(
            page([order("A1"), order("A2")], "c2"),
            page([order("A2"), order("A1")], "c3"),
            page([order("A1")]),
            log=self.store.calls,
        )

        result = self.sync(client)

        self.assertEqual(
            self.store.calls,
            [
                ("list_orders", None),
                ("get", "A1"), ("get", "A2"), ("upsert_many", ("A1", "A2")),
                ("list_orders", "c2"),
                ("list_orders", "c3"),
            ],
        )
        self.assertEqual(result, counts(fetched=5, stored=2, duplicates=3))

    def test_duplicates_are_tracked_per_sync_not_across_syncs(self):
        store = FakeStore()

        first = sync_orders(
            FakeClient(page([order("A1")])), store, sleep=self.sleep
        )
        second = sync_orders(
            FakeClient(page([order("A1", total="5.00")])), store, sleep=self.sleep
        )
        third = sync_orders(
            FakeClient(page([order("A1", total="5.00")])), store, sleep=self.sleep
        )

        self.assertEqual(first, counts(fetched=1, stored=1))
        self.assertEqual(second, counts(fetched=1, stored=1))
        self.assertEqual(third, counts(fetched=1, unchanged=1))
        self.assertEqual(store.data["A1"]["total"], "5.00")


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
        # The retried page is applied once, as one batch.
        self.assertEqual(self.store.batch_ids, [["A1"], ["A2"]])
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
        self.assertEqual(store.batch_ids, [["A1", "A2"], ["A3"]])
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
        lookups = [("get", "A1"), ("get", "A2"), ("delete", "C1"), ("get", "A3")]
        batch = ("upsert_many", ("A1", "A2", "A3"))
        # failing call -> store calls made up to and including the failure
        cases = {
            ("get", "A2"): lookups[:2],
            ("delete", "C1"): lookups[:3],
            batch: lookups + [batch],
        }
        for (method, arg), expected_calls in cases.items():
            with self.subTest(failing=method):
                boom = OSError(f"{method} failed")
                store = FakeStore(fail=(method, arg, boom))
                client = FakeClient(
                    page([dict(o) for o in orders], "c2"), page([order("B1")])
                )
                sleep = mock.Mock(name="sleep")

                with self.assertRaises(OSError) as ctx:
                    sync_orders(client, store, sleep=sleep)

                self.assertIs(ctx.exception, boom)
                # Stops at the failing call: no retry, nothing after it.
                self.assertEqual(store.calls, expected_calls)
                # The page's batch is sent last, so none of it was saved.
                self.assertEqual(store.batches, [])
                self.assertEqual(client.cursors, [None])
                sleep.assert_not_called()

    def test_upsert_many_failure_keeps_earlier_pages_and_stops_fetching(self):
        boom = OSError("upsert_many failed")
        store = FakeStore(fail=("upsert_many", ("A2",), boom))
        client = FakeClient(
            page([order("A1")], "c2"),
            page([order("A2")], "c3"),
            page([order("A3")]),
        )

        with self.assertRaises(OSError) as ctx:
            self.sync(client, store)

        self.assertIs(ctx.exception, boom)
        self.assertEqual(store.batch_ids, [["A1"]])
        self.assertEqual(client.cursors, [None, "c2"])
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

    def test_result_has_exactly_the_six_count_keys(self):
        result = sync_orders(FakeClient(page([])), FakeStore(), sleep=mock.Mock())

        self.assertEqual(
            set(result),
            {"fetched", "stored", "skipped", "unchanged", "deleted", "duplicates"},
        )


if __name__ == "__main__":
    unittest.main()
