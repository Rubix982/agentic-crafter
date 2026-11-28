import inspect
import time
import unittest
from unittest import mock

from order_sync import SyncFailed, TransientError, sync_orders


class FakeClient:
    """Serves scripted outcomes per cursor, in order.

    ``script`` maps a cursor to a list of outcomes; each outcome is either a
    page dict to return or an exception instance to raise. Asking for an
    unscripted cursor (KeyError) or calling a cursor more often than scripted
    (IndexError) fails the test loudly. If ``log`` is given, each call is also
    appended to it as ``("list_orders", cursor)``. Sharing that list with a
    FakeStore shows how fetches and store calls interleave.
    """

    def __init__(self, script, log=None):
        self._script = {cursor: list(outcomes) for cursor, outcomes in script.items()}
        self.calls = []
        self._log = log

    def list_orders(self, cursor):
        self.calls.append(cursor)
        if self._log is not None:
            self._log.append(("list_orders", cursor))
        outcome = self._script[cursor].pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome


class FakeStore:
    """A dict-backed store that records every call in a single ordered log.

    ``existing`` pre-populates the store. ``calls`` holds ``("get", id)``,
    ``("delete", id)`` and ``("upsert_many", (id, ...))`` tuples, so tests can
    check which calls were made and in what order. ``batches`` keeps the
    exact ``items`` argument of each ``upsert_many`` call. ``calls`` can be a
    list shared with a FakeClient's ``log``.

    Single-order ``upsert`` is no longer allowed, so it fails the test
    outright if it is ever called.
    """

    def __init__(self, existing=None, calls=None):
        self.data = dict(existing or {})
        self.calls = [] if calls is None else calls
        self.batches = []

    def get(self, order_id):
        self.calls.append(("get", order_id))
        return self.data.get(order_id)

    def upsert(self, order_id, order):
        raise AssertionError(f"upsert({order_id!r}) called; use upsert_many")

    def upsert_many(self, items):
        self.calls.append(("upsert_many", tuple(order_id for order_id, _ in items)))
        self.batches.append(items)
        for order_id, order in items:
            self.data[order_id] = order

    def delete(self, order_id):
        self.calls.append(("delete", order_id))
        self.data.pop(order_id, None)


def page(orders, next_cursor=None):
    return {"orders": orders, "next_cursor": next_cursor}


def order(order_id, status="paid", total="10.00"):
    return {"id": order_id, "status": status, "total": total}


def counts(fetched=0, stored=0, skipped=0, unchanged=0, deleted=0, duplicates=0):
    """The full result dict; assertEqual on it still catches missing/extra keys."""
    return {
        "fetched": fetched,
        "stored": stored,
        "skipped": skipped,
        "unchanged": unchanged,
        "deleted": deleted,
        "duplicates": duplicates,
    }


class SyncOrdersTestBase(unittest.TestCase):
    def run_sync(self, script, existing=None):
        self.client = FakeClient(script)
        self.store = FakeStore(existing)
        self.sleeps = []
        return sync_orders(self.client, self.store, sleep=self.sleeps.append)

    def stored_ids(self):
        """Every id passed to upsert_many, flattened across calls."""
        return [order_id for ids in self.batch_ids() for order_id in ids]

    def batch_ids(self):
        """The ids of each upsert_many call, one list per call."""
        return [[order_id for order_id, _ in batch] for batch in self.store.batches]

    def calls_to(self, method):
        return [order_id for name, order_id in self.store.calls if name == method]


class PaginationTests(SyncOrdersTestBase):
    def test_single_page_stores_all_orders(self):
        result = self.run_sync({None: [page([order("A1"), order("A2")])]})

        self.assertEqual(result, counts(fetched=2, stored=2))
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
        self.assertEqual(result, counts(fetched=4, stored=4))
        self.assertEqual(self.sleeps, [])

    def test_empty_page_with_next_cursor_does_not_stop_sync(self):
        result = self.run_sync({
            None: [page([], next_cursor="c1")],
            "c1": [page([order("B1")])],
        })

        self.assertEqual(self.client.calls, [None, "c1"])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_no_orders_at_all(self):
        result = self.run_sync({None: [page([])]})

        self.assertEqual(result, counts())
        self.assertEqual(self.store.calls, [])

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

        self.assertEqual(result, counts(fetched=4, stored=2, skipped=2))
        self.assertEqual(self.stored_ids(), ["A1", "A3"])

    def test_skipped_counts_span_pages(self):
        result = self.run_sync({
            None: [page([order("A1", status="test")], next_cursor="c1")],
            "c1": [page([order("B1"), order("B2", status="test")])],
        })

        self.assertEqual(result, counts(fetched=3, stored=1, skipped=2))

    def test_only_exact_status_test_is_skipped(self):
        orders = [
            order("A1", status="Test"),
            order("A2", status="testing"),
            {"id": "A3", "total": "1.00"},  # no status at all
        ]
        result = self.run_sync({None: [page(orders)]})

        self.assertEqual(result, counts(fetched=3, stored=3))

    def test_test_orders_never_touch_the_store(self):
        # Not saved, so no get (the pre-save check) and no delete either.
        result = self.run_sync(
            {None: [page([order("A1", status="test")])]},
            existing={"A1": order("A1", status="paid")},
        )

        self.assertEqual(result, counts(fetched=1, skipped=1))
        self.assertEqual(self.store.calls, [])
        self.assertEqual(self.store.data, {"A1": order("A1", status="paid")})

    def test_upsert_many_receives_a_list_of_id_and_order_pairs_as_received(self):
        original = order("A17", status="paid", total="12.00")
        self.run_sync({None: [page([original])]})

        [items] = self.store.batches
        self.assertIsInstance(items, list)
        [(order_id, saved)] = items
        self.assertEqual(order_id, "A17")
        self.assertIs(saved, original)
        self.assertEqual(saved, {"id": "A17", "status": "paid", "total": "12.00"})


class ChangeDetectionTests(SyncOrdersTestBase):
    def test_get_is_called_for_each_order_before_the_page_is_saved(self):
        self.run_sync({None: [page([order("A1"), order("A2")])]})

        self.assertEqual(
            self.store.calls,
            [("get", "A1"), ("get", "A2"), ("upsert_many", ("A1", "A2"))],
        )

    def test_new_order_missing_from_store_is_stored(self):
        result = self.run_sync({None: [page([order("A1")])]})

        self.assertEqual(result, counts(fetched=1, stored=1))
        self.assertEqual(self.stored_ids(), ["A1"])

    def test_equal_existing_order_is_unchanged_and_not_upserted(self):
        result = self.run_sync(
            {None: [page([order("A1", total="12.00")])]},
            existing={"A1": order("A1", total="12.00")},
        )

        self.assertEqual(result, counts(fetched=1, unchanged=1))
        self.assertEqual(self.store.calls, [("get", "A1")])

    def test_equality_is_by_value_not_identity(self):
        incoming = order("A1")
        existing = dict(incoming)
        self.assertIsNot(existing, incoming)

        result = self.run_sync({None: [page([incoming])]}, existing={"A1": existing})

        self.assertEqual(result, counts(fetched=1, unchanged=1))
        self.assertEqual(self.store.batches, [])

    def test_different_existing_order_is_upserted(self):
        result = self.run_sync(
            {None: [page([order("A1", status="refunded", total="12.00")])]},
            existing={"A1": order("A1", status="paid", total="12.00")},
        )

        self.assertEqual(result, counts(fetched=1, stored=1))
        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", ("A1",))])
        self.assertEqual(self.store.data["A1"]["status"], "refunded")

    def test_every_field_takes_part_in_the_comparison(self):
        # An extra field on either side makes the orders different; no
        # normalisation such as "12.0" == "12.00" is applied either.
        incoming = [
            order("A1"),
            order("A2"),
            order("A3", total="12.0"),
        ]
        existing = {
            "A1": dict(order("A1"), note="old"),
            "A2": {"id": "A2", "status": "paid"},
            "A3": order("A3", total="12.00"),
        }
        result = self.run_sync({None: [page(incoming)]}, existing=existing)

        self.assertEqual(result, counts(fetched=3, stored=3))
        self.assertEqual(self.stored_ids(), ["A1", "A2", "A3"])

    def test_unchanged_and_stored_are_counted_separately_across_pages(self):
        result = self.run_sync(
            {
                None: [page([order("A1"), order("A2")], next_cursor="c1")],
                "c1": [page([order("B1", total="99.00"), order("B2")])],
            },
            existing={"A1": order("A1"), "B1": order("B1", total="1.00")},
        )

        self.assertEqual(result, counts(fetched=4, stored=3, unchanged=1))
        self.assertEqual(self.batch_ids(), [["A2"], ["B1", "B2"]])


class DeletionTests(SyncOrdersTestBase):
    def test_cancelled_order_is_deleted_not_saved(self):
        result = self.run_sync(
            {None: [page([order("A1", status="cancelled")])]},
            existing={"A1": order("A1", status="paid")},
        )

        self.assertEqual(result, counts(fetched=1, deleted=1))
        # Only delete: no pre-save get and no upsert.
        self.assertEqual(self.store.calls, [("delete", "A1")])
        self.assertNotIn("A1", self.store.data)

    def test_cancelled_order_absent_from_store_is_still_deleted_and_counted(self):
        # The spec says to call delete for every cancelled order; "deleted"
        # counts delete calls, not only orders that happened to exist.
        result = self.run_sync({None: [page([order("A1", status="cancelled")])]})

        self.assertEqual(result, counts(fetched=1, deleted=1))
        self.assertEqual(self.store.calls, [("delete", "A1")])

    def test_only_exact_status_cancelled_is_deleted(self):
        orders = [
            order("A1", status="Cancelled"),
            order("A2", status="canceled"),
            order("A3", status="cancelled "),
        ]
        result = self.run_sync({None: [page(orders)]})

        self.assertEqual(result, counts(fetched=3, stored=3))
        self.assertEqual(self.calls_to("delete"), [])
        self.assertEqual(self.stored_ids(), ["A1", "A2", "A3"])

    def test_deleted_counts_span_pages(self):
        result = self.run_sync({
            None: [page([order("A1", status="cancelled")], next_cursor="c1")],
            "c1": [page([order("B1"), order("B2", status="cancelled")])],
        })

        self.assertEqual(result, counts(fetched=3, stored=1, deleted=2))
        self.assertEqual(self.calls_to("delete"), ["A1", "B2"])


class BatchingTests(SyncOrdersTestBase):
    def test_each_page_is_saved_with_one_upsert_many_call_in_page_order(self):
        result = self.run_sync({
            None: [page([order("A1"), order("A2")], next_cursor="c1")],
            "c1": [page([order("B1")], next_cursor="c2")],
            "c2": [page([order("C1"), order("C2"), order("C3")])],
        })

        self.assertEqual(self.batch_ids(), [["A1", "A2"], ["B1"], ["C1", "C2", "C3"]])
        self.assertEqual(result, counts(fetched=6, stored=6))

    def test_batch_keeps_page_order_around_orders_not_saved(self):
        orders = [
            order("N1"),
            order("T1", status="test"),
            order("U1"),
            order("N2"),
            order("X1", status="cancelled"),
            order("N3"),
        ]
        self.run_sync({None: [page(orders)]}, existing={"U1": order("U1")})

        self.assertEqual(self.batch_ids(), [["N1", "N2", "N3"]])

    def test_page_with_nothing_to_save_makes_no_upsert_many_call(self):
        result = self.run_sync(
            {
                None: [page([], next_cursor="c1")],
                "c1": [page(
                    [
                        order("T1", status="test"),
                        order("U1"),
                        order("X1", status="cancelled"),
                    ],
                    next_cursor="c2",
                )],
                "c2": [page([order("C1")])],
            },
            existing={"U1": order("U1")},
        )

        self.assertEqual(self.batch_ids(), [["C1"]])
        self.assertEqual(
            result, counts(fetched=4, stored=1, skipped=1, unchanged=1, deleted=1)
        )

    def test_page_is_saved_before_the_next_page_is_fetched(self):
        log = []
        client = FakeClient(
            {
                None: [page([order("A1"), order("X1", status="cancelled")], "c1")],
                "c1": [page([order("B1")])],
            },
            log=log,
        )
        store = FakeStore(calls=log)

        sync_orders(client, store, sleep=lambda seconds: None)

        self.assertEqual(
            log,
            [
                ("list_orders", None),
                ("get", "A1"),
                ("delete", "X1"),
                ("upsert_many", ("A1",)),
                ("list_orders", "c1"),
                ("get", "B1"),
                ("upsert_many", ("B1",)),
            ],
        )

    def test_single_order_upsert_is_never_used(self):
        # A bare Mock accepts any method, so this checks upsert is not called
        # at all, not just that FakeStore would have refused it.
        first, second = order("A1"), order("A2")
        store = mock.Mock()
        store.get.return_value = None
        client = FakeClient({None: [page([first, second])]})

        result = sync_orders(client, store, sleep=lambda seconds: None)

        store.upsert.assert_not_called()
        store.upsert_many.assert_called_once_with([("A1", first), ("A2", second)])
        self.assertEqual(result, counts(fetched=2, stored=2))

    def test_upsert_many_errors_propagate_and_stop_the_sync(self):
        boom = RuntimeError("store unavailable")
        store = FakeStore()
        store.upsert_many = mock.Mock(side_effect=boom)
        client = FakeClient({
            None: [page([order("A1")], next_cursor="c1")],
            "c1": [page([order("B1")])],
        })
        sleeps = []

        with self.assertRaises(RuntimeError) as ctx:
            sync_orders(client, store, sleep=sleeps.append)

        self.assertIs(ctx.exception, boom)
        store.upsert_many.assert_called_once()
        self.assertEqual(client.calls, [None])
        self.assertEqual(sleeps, [])


class DuplicateTests(SyncOrdersTestBase):
    def test_repeat_on_a_later_page_is_counted_but_not_processed(self):
        result = self.run_sync({
            None: [page([order("A1"), order("A2")], next_cursor="c1")],
            "c1": [page([order("A1"), order("B1")])],
        })

        self.assertEqual(result, counts(fetched=4, stored=3, duplicates=1))
        # No get for the repeated A1, and it is not in the second batch.
        self.assertEqual(
            self.store.calls,
            [
                ("get", "A1"),
                ("get", "A2"),
                ("upsert_many", ("A1", "A2")),
                ("get", "B1"),
                ("upsert_many", ("B1",)),
            ],
        )

    def test_first_occurrence_wins_whatever_its_outcome(self):
        # Each later copy would trigger a different action if it were
        # processed; only the first copy's store calls may appear.
        cases = [
            # (name, existing A1, first copy, later copy, expected calls, counter)
            ("stored", None,
             order("A1", total="1.00"), order("A1", total="2.00"),
             [("get", "A1"), ("upsert_many", ("A1",))], "stored"),
            ("unchanged", order("A1"),
             order("A1"), order("A1", total="9.99"),
             [("get", "A1")], "unchanged"),
            ("skipped", None,
             order("A1", status="test"), order("A1", status="paid"),
             [], "skipped"),
            ("deleted", order("A1"),
             order("A1", status="cancelled"), order("A1", status="paid"),
             [("delete", "A1")], "deleted"),
            ("stored then cancelled", None,
             order("A1"), order("A1", status="cancelled"),
             [("get", "A1"), ("upsert_many", ("A1",))], "stored"),
        ]
        for name, existing, first, later, expected_calls, counter in cases:
            with self.subTest(name):
                result = self.run_sync(
                    {
                        None: [page([first], next_cursor="c1")],
                        "c1": [page([later])],
                    },
                    existing={"A1": existing} if existing else None,
                )

                self.assertEqual(
                    result, counts(fetched=2, duplicates=1, **{counter: 1})
                )
                self.assertEqual(self.store.calls, expected_calls)

    def test_later_copy_does_not_overwrite_the_first(self):
        first = order("A1", total="1.00")
        self.run_sync({
            None: [page([first], next_cursor="c1")],
            "c1": [page([order("A1", total="2.00")])],
        })

        self.assertIs(self.store.data["A1"], first)

    def test_repeat_within_one_page_is_saved_once(self):
        first = order("A1", total="1.00")
        result = self.run_sync({
            None: [page([first, order("A2"), order("A1", total="2.00")])],
        })

        self.assertEqual(result, counts(fetched=3, stored=2, duplicates=1))
        self.assertEqual(self.batch_ids(), [["A1", "A2"]])
        self.assertIs(self.store.batches[0][0][1], first)

    def test_page_of_only_duplicates_makes_no_upsert_many_call(self):
        result = self.run_sync({
            None: [page([order("A1"), order("A2")], next_cursor="c1")],
            "c1": [page([order("A2"), order("A1")])],
        })

        self.assertEqual(result, counts(fetched=4, stored=2, duplicates=2))
        self.assertEqual(self.batch_ids(), [["A1", "A2"]])

    def test_every_extra_occurrence_counts_as_a_duplicate(self):
        result = self.run_sync({
            None: [page([order("A1")], next_cursor="c1")],
            "c1": [page([order("A1")], next_cursor="c2")],
            "c2": [page([order("A1")])],
        })

        self.assertEqual(result, counts(fetched=3, stored=1, duplicates=2))

    def test_ids_are_not_remembered_between_syncs(self):
        store = FakeStore()
        script = {None: [page([order("A1")])]}

        first = sync_orders(FakeClient(script), store, sleep=lambda seconds: None)
        second = sync_orders(FakeClient(script), store, sleep=lambda seconds: None)

        self.assertEqual(first, counts(fetched=1, stored=1))
        # Processed again (get, found equal), not treated as a duplicate.
        self.assertEqual(second, counts(fetched=1, unchanged=1))
        self.assertEqual(
            store.calls,
            [("get", "A1"), ("upsert_many", ("A1",)), ("get", "A1")],
        )


class ResultTests(SyncOrdersTestBase):
    def test_result_has_exactly_the_six_documented_keys(self):
        result = self.run_sync({None: [page([])]})

        self.assertEqual(
            set(result),
            {"fetched", "stored", "skipped", "unchanged", "deleted", "duplicates"},
        )

    def test_mixed_page_puts_every_order_in_exactly_one_bucket(self):
        orders = [
            order("N1"),                        # new -> stored
            order("C1", total="2.00"),          # changed -> stored
            order("U1"),                        # equal -> unchanged
            order("T1", status="test"),         # skipped
            order("X1", status="cancelled"),    # deleted
        ]
        existing = {
            "C1": order("C1", total="1.00"),
            "U1": order("U1"),
            "X1": order("X1"),
        }
        result = self.run_sync({None: [page(orders)]}, existing=existing)

        self.assertEqual(
            result, counts(fetched=5, stored=2, unchanged=1, skipped=1, deleted=1)
        )
        self.assertEqual(
            result["fetched"],
            sum(result[k] for k in ("stored", "unchanged", "skipped", "deleted")),
        )
        self.assertEqual(
            self.store.calls,
            [
                ("get", "N1"),
                ("get", "C1"),
                ("get", "U1"),
                ("delete", "X1"),
                ("upsert_many", ("N1", "C1")),
            ],
        )
        self.assertEqual(
            self.store.data,
            {"N1": order("N1"), "C1": order("C1", total="2.00"), "U1": order("U1")},
        )

    def test_counts_add_up_across_pages_with_duplicates(self):
        result = self.run_sync(
            {
                None: [page(
                    [order("N1"), order("U1"), order("T1", status="test")],
                    next_cursor="c1",
                )],
                "c1": [page([
                    order("N1", total="5.00"),          # duplicate
                    order("X1", status="cancelled"),    # deleted
                    order("T1"),                        # duplicate
                    order("N2"),                        # stored
                    order("X1", status="cancelled"),    # duplicate
                ])],
            },
            existing={"U1": order("U1")},
        )

        self.assertEqual(
            result,
            counts(
                fetched=8, stored=2, unchanged=1, skipped=1, deleted=1, duplicates=3
            ),
        )
        self.assertEqual(
            result["fetched"],
            sum(v for k, v in result.items() if k != "fetched"),
        )


class RetryTests(SyncOrdersTestBase):
    def test_succeeds_on_second_attempt_after_sleeping_1(self):
        result = self.run_sync({
            None: [TransientError(), page([order("A1")])],
        })

        self.assertEqual(self.client.calls, [None, None])
        self.assertEqual(self.sleeps, [1])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_succeeds_on_third_attempt_after_sleeping_1_then_2(self):
        result = self.run_sync({
            None: [TransientError(), TransientError(), page([order("A1")])],
        })

        self.assertEqual(self.client.calls, [None, None, None])
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(result, counts(fetched=1, stored=1))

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
        self.assertEqual(result, counts(fetched=2, stored=2))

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
        self.assertEqual(self.store.calls, [])

    def test_failure_stops_sync_and_keeps_earlier_pages_applied(self):
        with self.assertRaises(SyncFailed):
            self.run_sync(
                {
                    None: [page(
                        [order("A1"), order("A2", status="cancelled")],
                        next_cursor="c1",
                    )],
                    "c1": [TransientError()] * 3,
                    "c2": [page([order("C1")])],
                },
                existing={"A2": order("A2")},
            )

        self.assertEqual(self.stored_ids(), ["A1"])
        self.assertEqual(self.calls_to("delete"), ["A2"])
        self.assertEqual(self.store.data, {"A1": order("A1")})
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
