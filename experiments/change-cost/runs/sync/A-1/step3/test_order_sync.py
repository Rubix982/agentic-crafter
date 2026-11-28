import copy
import inspect
import time
import unittest
from unittest import mock

from order_sync import SyncFailed, TransientError, sync_orders


def page(orders, next_cursor=None):
    return {"orders": orders, "next_cursor": next_cursor}


def order(order_id, status="paid", total="12.00"):
    return {"id": order_id, "status": status, "total": total}


def pairs(*orders):
    """The (order_id, order) items expected in one upsert_many call."""
    return [(o["id"], o) for o in orders]


def counts(fetched=0, stored=0, skipped=0, unchanged=0, deleted=0, duplicates=0):
    """The full result dict sync_orders must return (unlisted counters are 0)."""
    return {
        "fetched": fetched,
        "stored": stored,
        "skipped": skipped,
        "unchanged": unchanged,
        "deleted": deleted,
        "duplicates": duplicates,
    }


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
    """In-memory store that records every call, in order, in ``calls``.

    Orders are deep-copied on the way in and out, like a real store would
    serialise them, so the code under test can only rely on equality, never
    on getting back the same object. ``upsert_many`` records a copy of the
    items exactly as passed, so comparing it with a list of tuples also checks
    the container types. ``upsert`` must no longer be used.
    """

    def __init__(self, initial=None):
        self.data = copy.deepcopy(dict(initial or {}))
        self.calls = []

    def get(self, order_id):
        self.calls.append(("get", order_id))
        return copy.deepcopy(self.data.get(order_id))

    def upsert_many(self, items):
        items = copy.deepcopy(items)
        self.calls.append(("upsert_many", items))
        for order_id, order in items:
            self.data[order_id] = order

    def upsert(self, order_id, order):
        raise AssertionError(
            "upsert(%r, ...) called; orders must be saved with upsert_many" % (order_id,)
        )

    def delete(self, order_id):
        self.calls.append(("delete", order_id))
        self.data.pop(order_id, None)

    @property
    def batches(self):
        """The items of each upsert_many call, in call order."""
        return [call[1] for call in self.calls if call[0] == "upsert_many"]

    @property
    def deletes(self):
        return [call[1] for call in self.calls if call[0] == "delete"]


class FakeSleep:
    def __init__(self):
        self.calls = []

    def __call__(self, seconds):
        self.calls.append(seconds)


class SyncTestCase(unittest.TestCase):
    def run_sync(self, script, initial=None):
        self.client = FakeClient(script)
        self.store = FakeStore(initial)
        self.sleep = FakeSleep()
        return sync_orders(self.client, self.store, sleep=self.sleep)


class PaginationTests(SyncTestCase):
    def test_single_page_starts_with_none_cursor(self):
        a1 = order("A1")
        result = self.run_sync({None: [page([a1])]})

        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.store.batches, [pairs(a1)])
        self.assertEqual(result, counts(fetched=1, stored=1))
        self.assertEqual(self.sleep.calls, [])

    def test_follows_next_cursor_until_none_in_order(self):
        a1, a2, a3, a4 = order("A1"), order("A2"), order("A3"), order("A4")
        result = self.run_sync({
            None: [page([a1, a2], "c2")],
            "c2": [page([a3], "c3")],
            "c3": [page([a4], None)],
        })

        self.assertEqual(self.client.calls, [None, "c2", "c3"])
        self.assertEqual(self.store.batches, [pairs(a1, a2), pairs(a3), pairs(a4)])
        self.assertEqual(result, counts(fetched=4, stored=4))

    def test_empty_result(self):
        result = self.run_sync({None: [page([])]})

        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.store.calls, [])
        self.assertEqual(result, counts())

    def test_empty_page_in_the_middle_does_not_stop_sync(self):
        a1, a2 = order("A1"), order("A2")
        result = self.run_sync({
            None: [page([a1], "c2")],
            "c2": [page([], "c3")],
            "c3": [page([a2])],
        })

        self.assertEqual(self.client.calls, [None, "c2", "c3"])
        self.assertEqual(self.store.batches, [pairs(a1), pairs(a2)])
        self.assertEqual(result, counts(fetched=2, stored=2))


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

        self.assertEqual(self.store.batches, [pairs(a1), pairs(a2)])
        self.assertEqual(result, counts(fetched=4, stored=2, skipped=2))

    def test_all_test_orders(self):
        result = self.run_sync({None: [page([order("T1", "test"), order("T2", "test")])]})

        self.assertEqual(self.store.calls, [])
        self.assertEqual(result, counts(fetched=2, skipped=2))

    def test_status_match_is_exact(self):
        upper = order("U1", status="TEST")
        prefixed = order("U2", status="testing")
        result = self.run_sync({None: [page([upper, prefixed])]})

        self.assertEqual(self.store.batches, [pairs(upper, prefixed)])
        self.assertEqual(result, counts(fetched=2, stored=2))

    def test_saved_item_is_the_whole_order(self):
        a17 = {"id": "A17", "status": "paid", "total": "12.00", "extra": [1, 2]}
        self.run_sync({None: [page([a17])]})

        self.assertEqual(
            self.store.batches,
            [[("A17", {"id": "A17", "status": "paid", "total": "12.00", "extra": [1, 2]})]],
        )


class RetryTests(SyncTestCase):
    def test_one_transient_failure_then_success(self):
        a1 = order("A1")
        result = self.run_sync({None: [TransientError("boom"), page([a1])]})

        self.assertEqual(self.client.calls, [None, None])
        self.assertEqual(self.sleep.calls, [1])
        self.assertEqual(self.store.batches, [pairs(a1)])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_two_transient_failures_then_success(self):
        a1, a2 = order("A1"), order("A2")
        result = self.run_sync({
            None: [page([a1], "c2")],
            "c2": [TransientError(), TransientError(), page([a2])],
        })

        self.assertEqual(self.client.calls, [None, "c2", "c2", "c2"])
        self.assertEqual(self.sleep.calls, [1, 2])
        self.assertEqual(self.store.batches, [pairs(a1), pairs(a2)])
        self.assertEqual(result, counts(fetched=2, stored=2))

    def test_attempts_are_counted_per_page(self):
        a1, a2 = order("A1"), order("A2")
        result = self.run_sync({
            None: [TransientError(), TransientError(), page([a1], "c2")],
            "c2": [TransientError(), TransientError(), page([a2])],
        })

        self.assertEqual(self.client.calls, [None] * 3 + ["c2"] * 3)
        self.assertEqual(self.sleep.calls, [1, 2, 1, 2])
        self.assertEqual(result, counts(fetched=2, stored=2))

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
        self.assertEqual(self.store.batches, [pairs(a1)])

    def test_first_page_failure_reports_none_cursor(self):
        with self.assertRaises(SyncFailed) as ctx:
            self.run_sync({None: [TransientError()] * 3})

        self.assertIsNone(ctx.exception.cursor)
        self.assertEqual(self.client.calls, [None, None, None])
        self.assertEqual(self.sleep.calls, [1, 2])
        self.assertEqual(self.store.calls, [])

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
        self.assertEqual(result, counts(fetched=1, stored=1))


class UnchangedTests(SyncTestCase):
    """Change 2, rule 1: look the order up first; don't save it if equal."""

    def test_get_is_called_before_saving(self):
        a1 = order("A1")
        result = self.run_sync({None: [page([a1])]})

        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", pairs(a1))])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_equal_saved_order_is_not_saved(self):
        result = self.run_sync(
            {None: [page([order("A1")])]},
            initial={"A1": order("A1")},  # a separate but equal dict
        )

        self.assertEqual(self.store.calls, [("get", "A1")])
        self.assertEqual(result, counts(fetched=1, unchanged=1))

    def test_differing_saved_order_is_saved(self):
        cases = {
            "different total": order("A1", total="15.00"),
            "different status": order("A1", status="refunded"),
            "extra field": dict(order("A1"), note="gift"),
            "missing field": {"id": "A1", "status": "paid"},
        }
        for name, new in cases.items():
            with self.subTest(name):
                result = self.run_sync({None: [page([new])]}, initial={"A1": order("A1")})

                self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", pairs(new))])
                self.assertEqual(self.store.data["A1"], new)
                self.assertEqual(result, counts(fetched=1, stored=1))

    def test_stored_counts_only_saved_orders_across_pages(self):
        a1, a2, a3 = order("A1"), order("A2", total="20.00"), order("A3")
        result = self.run_sync(
            {
                None: [page([a1, a2], "c2")],
                "c2": [page([a3])],
            },
            initial={"A1": order("A1"), "A2": order("A2", total="2.00")},
        )

        self.assertEqual(self.store.batches, [pairs(a2), pairs(a3)])
        self.assertEqual(result, counts(fetched=3, stored=2, unchanged=1))

    def test_second_sync_of_same_data_writes_nothing(self):
        # Also shows that ids seen in an earlier sync are not duplicates.
        def script():
            return {
                None: [page([order("A1"), order("A2")], "c2")],
                "c2": [page([order("A3")])],
            }

        store = FakeStore()
        first = sync_orders(FakeClient(script()), store, sleep=FakeSleep())
        store.calls.clear()
        second = sync_orders(FakeClient(script()), store, sleep=FakeSleep())

        self.assertEqual(first, counts(fetched=3, stored=3))
        self.assertEqual(second, counts(fetched=3, unchanged=3))
        self.assertEqual(store.calls, [("get", "A1"), ("get", "A2"), ("get", "A3")])


class CancelledTests(SyncTestCase):
    """Change 2, rule 2: cancelled orders are deleted, never saved."""

    def test_cancelled_order_is_deleted_not_saved(self):
        c1 = order("C1", status="cancelled")
        result = self.run_sync({None: [page([c1])]}, initial={"C1": order("C1")})

        self.assertEqual(self.store.calls, [("delete", "C1")])
        self.assertNotIn("C1", self.store.data)
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancelled_order_not_in_store_is_still_deleted(self):
        result = self.run_sync({None: [page([order("C1", status="cancelled")])]})

        self.assertEqual(self.store.calls, [("delete", "C1")])
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancelled_order_equal_to_saved_copy_is_deleted_not_unchanged(self):
        c1 = order("C1", status="cancelled")
        result = self.run_sync({None: [page([c1])]}, initial={"C1": c1})

        self.assertEqual(self.store.calls, [("delete", "C1")])
        self.assertNotIn("C1", self.store.data)
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancelled_status_match_is_exact(self):
        variants = [
            order("V1", status="Cancelled"),
            order("V2", status="CANCELLED"),
            order("V3", status="canceled"),
        ]
        result = self.run_sync({None: [page(variants)]})

        self.assertEqual(self.store.deletes, [])
        self.assertEqual(self.store.batches, [pairs(*variants)])
        self.assertEqual(result, counts(fetched=3, stored=3))

    def test_test_orders_do_not_touch_the_store(self):
        saved = order("T1")
        result = self.run_sync({None: [page([order("T1", status="test")])]}, initial={"T1": saved})

        self.assertEqual(self.store.calls, [])
        self.assertEqual(self.store.data, {"T1": saved})
        self.assertEqual(result, counts(fetched=1, skipped=1))


class BatchingTests(SyncTestCase):
    """Change 3, rule 1: one upsert_many call per page with something to save."""

    def test_one_call_per_page_in_page_order_after_the_lookups(self):
        s1 = order("S1")
        u1 = order("U1")
        s2 = order("S2", total="5.00")
        c1 = order("C1", status="cancelled")
        t1 = order("T1", status="test")
        s3 = order("S3")
        result = self.run_sync(
            {None: [page([s1, u1, s2, c1, t1, s3])]},
            initial={"U1": order("U1"), "S2": order("S2", total="1.00")},
        )

        self.assertEqual(
            self.store.calls,
            [
                ("get", "S1"),
                ("get", "U1"),
                ("get", "S2"),
                ("delete", "C1"),
                ("get", "S3"),
                ("upsert_many", pairs(s1, s2, s3)),
            ],
        )
        self.assertEqual(
            result, counts(fetched=6, stored=3, unchanged=1, deleted=1, skipped=1)
        )

    def test_no_call_for_pages_with_nothing_to_save(self):
        a1 = order("A1")
        result = self.run_sync(
            {
                None: [page([order("U1"), order("T1", "test"), order("C1", "cancelled")], "c2")],
                "c2": [page([], "c3")],
                "c3": [page([a1], "c4")],
                "c4": [page([order("U2")])],
            },
            initial={"U1": order("U1"), "U2": order("U2")},
        )

        self.assertEqual(self.store.batches, [pairs(a1)])
        self.assertEqual(
            result, counts(fetched=5, stored=1, unchanged=2, skipped=1, deleted=1)
        )

    def test_each_page_is_saved_before_the_next_page_is_fetched(self):
        store = FakeStore()
        saved_ids_at_fetch = {}

        class RecordingClient(FakeClient):
            def list_orders(self, cursor):
                saved_ids_at_fetch[cursor] = sorted(store.data)
                return super().list_orders(cursor)

        client = RecordingClient({
            None: [page([order("A1")], "c2")],
            "c2": [page([order("A2"), order("A3")], "c3")],
            "c3": [page([order("A4")])],
        })
        sync_orders(client, store, sleep=FakeSleep())

        self.assertEqual(
            saved_ids_at_fetch,
            {None: [], "c2": ["A1"], "c3": ["A1", "A2", "A3"]},
        )

    def test_upsert_is_never_called(self):
        store = mock.Mock(spec=["get", "upsert", "upsert_many", "delete"])
        store.get.return_value = None
        client = FakeClient({
            None: [page([order("A1"), order("A2")], "c2")],
            "c2": [page([order("A3")])],
        })

        result = sync_orders(client, store, sleep=FakeSleep())

        store.upsert.assert_not_called()
        self.assertEqual(
            store.upsert_many.call_args_list,
            [
                mock.call(pairs(order("A1"), order("A2"))),
                mock.call(pairs(order("A3"))),
            ],
        )
        self.assertEqual(result, counts(fetched=3, stored=3))


class DuplicateTests(SyncTestCase):
    """Change 3, rule 2: each order id is handled at most once per sync."""

    def test_repeat_on_a_later_page_is_only_counted(self):
        a1 = order("A1")
        result = self.run_sync({
            None: [page([a1], "c2")],
            "c2": [page([order("A1")])],
        })

        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", pairs(a1))])
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_first_occurrence_wins_over_later_different_data(self):
        first = order("A1", total="12.00")
        result = self.run_sync({
            None: [page([first], "c2")],
            "c2": [page([order("A1", total="15.00")])],
        })

        self.assertEqual(self.store.batches, [pairs(first)])
        self.assertEqual(self.store.data, {"A1": first})
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_repeat_within_the_same_page_is_only_counted(self):
        a1, a2 = order("A1"), order("A2")
        result = self.run_sync({None: [page([a1, a2, order("A1", total="99.00")])]})

        self.assertEqual(
            self.store.calls,
            [("get", "A1"), ("get", "A2"), ("upsert_many", pairs(a1, a2))],
        )
        self.assertEqual(result, counts(fetched=3, stored=2, duplicates=1))

    def test_every_repeat_is_counted(self):
        a1 = order("A1")
        result = self.run_sync({
            None: [page([a1, order("A1")], "c2")],
            "c2": [page([order("A1"), order("A1", status="cancelled")])],
        })

        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", pairs(a1))])
        self.assertEqual(result, counts(fetched=4, stored=1, duplicates=3))

    def test_later_cancelled_occurrence_does_not_delete(self):
        a1 = order("A1")
        result = self.run_sync({
            None: [page([a1], "c2")],
            "c2": [page([order("A1", status="cancelled")])],
        })

        self.assertEqual(self.store.deletes, [])
        self.assertEqual(self.store.data, {"A1": a1})
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_later_occurrence_of_a_cancelled_order_is_not_saved(self):
        result = self.run_sync(
            {
                None: [page([order("C1", status="cancelled")], "c2")],
                "c2": [page([order("C1", status="paid")])],
            },
            initial={"C1": order("C1")},
        )

        self.assertEqual(self.store.calls, [("delete", "C1")])
        self.assertEqual(self.store.data, {})
        self.assertEqual(result, counts(fetched=2, deleted=1, duplicates=1))

    def test_later_occurrence_of_a_test_order_is_not_saved(self):
        result = self.run_sync({
            None: [page([order("T1", status="test")], "c2")],
            "c2": [page([order("T1", status="paid")])],
        })

        self.assertEqual(self.store.calls, [])
        self.assertEqual(result, counts(fetched=2, skipped=1, duplicates=1))

    def test_later_occurrence_of_an_unchanged_order_is_not_looked_up(self):
        result = self.run_sync(
            {
                None: [page([order("U1")], "c2")],
                "c2": [page([order("U1", total="50.00")])],
            },
            initial={"U1": order("U1")},
        )

        self.assertEqual(self.store.calls, [("get", "U1")])
        self.assertEqual(self.store.data, {"U1": order("U1")})
        self.assertEqual(result, counts(fetched=2, unchanged=1, duplicates=1))

    def test_ids_are_compared_exactly(self):
        upper, lower = order("A1"), order("a1")
        result = self.run_sync({None: [page([upper, lower])]})

        self.assertEqual(self.store.batches, [pairs(upper, lower)])
        self.assertEqual(result, counts(fetched=2, stored=2))


class MixedOutcomeTests(SyncTestCase):
    def test_every_order_is_counted_exactly_once(self):
        s1 = order("S1")                         # new           -> stored
        u1 = order("U1")                         # equal copy    -> unchanged
        t1 = order("T1", status="test")          # test          -> skipped
        c1 = order("C1", status="cancelled")     # not in store  -> deleted
        c2 = order("C2", status="cancelled")     # in store      -> deleted
        s2 = order("S2", total="99.00")          # changed       -> stored
        d1 = order("S1", total="1.00")           # repeated id   -> duplicates
        result = self.run_sync(
            {
                None: [page([s1, u1, t1], "c2")],
                "c2": [page([c1, d1, c2, s2])],
            },
            initial={"U1": order("U1"), "C2": order("C2"), "S2": order("S2", total="1.00")},
        )

        self.assertEqual(
            self.store.calls,
            [
                ("get", "S1"),
                ("get", "U1"),
                ("upsert_many", pairs(s1)),
                ("delete", "C1"),
                ("delete", "C2"),
                ("get", "S2"),
                ("upsert_many", pairs(s2)),
            ],
        )
        self.assertEqual(self.store.data, {"S1": s1, "U1": u1, "S2": s2})
        self.assertEqual(
            result,
            counts(fetched=7, stored=2, unchanged=1, skipped=1, deleted=2, duplicates=1),
        )

    def test_store_changes_before_a_failed_page_are_kept(self):
        n1 = order("N1")
        with self.assertRaises(SyncFailed) as ctx:
            self.run_sync(
                {
                    None: [page([order("C1", status="cancelled"), order("U1"), n1], "c2")],
                    "c2": [TransientError()] * 3,
                },
                initial={"C1": order("C1"), "U1": order("U1")},
            )

        self.assertEqual(ctx.exception.cursor, "c2")
        self.assertEqual(
            self.store.calls,
            [("delete", "C1"), ("get", "U1"), ("get", "N1"), ("upsert_many", pairs(n1))],
        )
        self.assertEqual(self.store.data, {"U1": order("U1"), "N1": n1})

    def test_store_errors_propagate_without_retry(self):
        class BrokenGetStore(FakeStore):
            def get(self, order_id):
                raise RuntimeError("store down")

        class BrokenSaveStore(FakeStore):
            def upsert_many(self, items):
                raise RuntimeError("store down")

        for store_class in (BrokenGetStore, BrokenSaveStore):
            with self.subTest(store_class.__name__):
                client = FakeClient({None: [page([order("A1")], "c2")], "c2": [page([])]})
                sleep = FakeSleep()
                with self.assertRaises(RuntimeError):
                    sync_orders(client, store_class(), sleep=sleep)

                self.assertEqual(client.calls, [None])
                self.assertEqual(sleep.calls, [])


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
