import inspect
import time
import unittest
from unittest import mock

from order_sync import SyncFailed, TransientError, sync_orders


def order(order_id, status="paid", total="12.00"):
    return {"id": order_id, "status": status, "total": total}


def page(orders, next_cursor=None):
    return {"orders": orders, "next_cursor": next_cursor}


def counts(fetched=0, stored=0, skipped=0, unchanged=0, deleted=0, duplicates=0):
    """The full result dict sync_orders must return; omitted counts are 0."""
    return {
        "fetched": fetched,
        "stored": stored,
        "skipped": skipped,
        "unchanged": unchanged,
        "deleted": deleted,
        "duplicates": duplicates,
    }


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
    """An in-memory store that logs every call, in order, in `calls`.

    `saved` maps id -> order; it can be seeded to stand for earlier syncs.
    There is deliberately no `upsert`: saves must go through `upsert_many`,
    so a stray `upsert` call fails the test with AttributeError.

    upsert_many records the very object it is given, not a copy, so comparing
    it with a list of tuples also checks that it is a list of (id, order) tuples.
    """

    def __init__(self, saved=None):
        self.saved = dict(saved or {})
        self.calls = []

    def get(self, order_id):
        self.calls.append(("get", order_id))
        return self.saved.get(order_id)

    def upsert_many(self, items):
        self.calls.append(("upsert_many", items))
        for order_id, order in items:
            self.saved[order_id] = order

    def delete(self, order_id):
        self.calls.append(("delete", order_id))
        self.saved.pop(order_id, None)

    @property
    def batches(self):
        """The items of each upsert_many call, in call order."""
        return [call[1] for call in self.calls if call[0] == "upsert_many"]

    @property
    def upserted_ids(self):
        """Every id passed to upsert_many, in order, across all calls."""
        return [order_id for batch in self.batches for order_id, _ in batch]


class SyncTestCase(unittest.TestCase):
    def sync(self, script, saved=None):
        """Run sync_orders against fakes; sleeps are recorded, never performed."""
        self.client = FakeClient(script)
        self.store = FakeStore(saved)
        self.sleeps = []
        return sync_orders(self.client, self.store, sleep=self.sleeps.append)


class PagingAndFilteringTest(SyncTestCase):
    def test_single_page_stores_real_orders_and_skips_test_orders(self):
        a, t, b = order("A1"), order("T1", status="test"), order("B2", status="shipped")

        result = self.sync({None: [page([a, t, b])]})

        self.assertEqual(result, counts(fetched=3, stored=2, skipped=1))
        self.assertEqual(self.store.batches, [[("A1", a), ("B2", b)]])
        self.assertEqual(self.client.calls, [None])
        self.assertEqual(self.sleeps, [])

    def test_upsert_many_receives_the_order_exactly_as_received(self):
        a = order("A1")

        self.sync({None: [page([a])]})

        self.assertIs(self.store.batches[0][0][1], a)

    def test_follows_cursors_in_order_until_next_cursor_is_none(self):
        a, b, c = order("A"), order("B", status="test"), order("C")

        result = self.sync({
            None: [page([a], "c1")],
            "c1": [page([b], "c2")],
            "c2": [page([c])],
        })

        self.assertEqual(self.client.calls, [None, "c1", "c2"])
        self.assertEqual(self.store.batches, [[("A", a)], [("C", c)]])
        self.assertEqual(result, counts(fetched=3, stored=2, skipped=1))

    def test_empty_pages_are_followed_and_counted_as_nothing(self):
        a = order("A")

        result = self.sync({
            None: [page([], "c1")],
            "c1": [page([a], "c2")],
            "c2": [page([])],
        })

        self.assertEqual(self.client.calls, [None, "c1", "c2"])
        self.assertEqual(self.store.batches, [[("A", a)]])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_no_orders_at_all(self):
        result = self.sync({None: [page([])]})

        self.assertEqual(result, counts())
        self.assertEqual(self.store.calls, [])

    def test_only_status_test_is_skipped(self):
        orders = [
            order("1", status="Test"),
            order("2", status="testing"),
            order("3", status="test"),
        ]
        no_status = {"id": "4", "total": "1.00"}

        result = self.sync({None: [page(orders + [no_status])]})

        self.assertEqual(self.store.upserted_ids, ["1", "2", "4"])
        self.assertEqual(result, counts(fetched=4, stored=3, skipped=1))

    def test_skipped_test_order_needs_no_id(self):
        result = self.sync({None: [page([{"status": "test"}])]})

        self.assertEqual(result, counts(fetched=1, skipped=1))
        self.assertEqual(self.store.calls, [])

    def test_order_without_id_stops_sync_before_its_page_is_written(self):
        for no_id in ({"status": "paid"}, {"status": "cancelled"}):
            with self.subTest(no_id=no_id):
                script = {None: [page([
                    order("A"), order("C", status="cancelled"), no_id, order("B"),
                ])]}

                with self.assertRaises(KeyError):
                    self.sync(script)

                self.assertEqual(self.store.calls, [])


class StoreChangesTest(SyncTestCase):
    def test_new_order_is_read_then_saved(self):
        a = order("A1")

        result = self.sync({None: [page([a])]})

        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", [("A1", a)])])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_order_equal_to_the_stored_one_is_not_upserted(self):
        # The stored copy is a separate but equal dict: equality, not identity.
        result = self.sync({None: [page([order("A1")])]}, saved={"A1": order("A1")})

        self.assertEqual(self.store.calls, [("get", "A1")])
        self.assertEqual(result, counts(fetched=1, unchanged=1))

    def test_order_that_differs_from_the_stored_one_is_saved(self):
        a = order("A1", total="15.00")

        result = self.sync({None: [page([a])]}, saved={"A1": order("A1", total="12.00")})

        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", [("A1", a)])])
        self.assertIs(self.store.saved["A1"], a)
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_cancelled_order_is_deleted_without_being_read_or_saved(self):
        c = order("C1", status="cancelled")

        result = self.sync({None: [page([c])]}, saved={"C1": order("C1")})

        self.assertEqual(self.store.calls, [("delete", "C1")])
        self.assertNotIn("C1", self.store.saved)
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancelled_order_not_in_the_store_is_still_deleted_and_counted(self):
        result = self.sync({None: [page([order("C1", status="cancelled")])]})

        self.assertEqual(self.store.calls, [("delete", "C1")])
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_test_orders_never_touch_the_store(self):
        result = self.sync(
            {None: [page([order("T1", status="test")])]},
            saved={"T1": order("T1")},
        )

        self.assertEqual(self.store.calls, [])
        self.assertEqual(result, counts(fetched=1, skipped=1))

    def test_only_status_cancelled_is_deleted(self):
        orders = [
            order("1", status="Cancelled"),
            order("2", status="canceled"),
            order("3", status="cancelled"),
        ]

        result = self.sync({None: [page(orders)]})

        self.assertEqual(self.store.upserted_ids, ["1", "2"])
        self.assertIn(("delete", "3"), self.store.calls)
        self.assertEqual(result, counts(fetched=3, stored=2, deleted=1))

    def test_mixed_page_reads_and_deletes_in_page_order_then_saves_once(self):
        new, same, test = order("N"), order("U"), order("T", status="test")
        cancelled, changed = order("C", status="cancelled"), order("B", total="99.00")
        saved = {"U": order("U"), "C": order("C"), "B": order("B")}

        result = self.sync({None: [page([new, same, test, cancelled, changed])]}, saved)

        self.assertEqual(self.store.calls, [
            ("get", "N"),
            ("get", "U"),
            ("delete", "C"),
            ("get", "B"),
            ("upsert_many", [("N", new), ("B", changed)]),
        ])
        self.assertEqual(
            result, counts(fetched=5, stored=2, skipped=1, unchanged=1, deleted=1)
        )


class BatchSavingTest(SyncTestCase):
    def test_each_page_is_saved_with_one_upsert_many_call_in_page_order(self):
        a, b, c = order("A"), order("B"), order("C")
        d, e = order("D"), order("E")

        result = self.sync({
            None: [page([a, b, c], "c1")],
            "c1": [page([d, e])],
        })

        self.assertEqual(self.store.batches, [
            [("A", a), ("B", b), ("C", c)],
            [("D", d), ("E", e)],
        ])
        self.assertEqual(result, counts(fetched=5, stored=5))

    def test_batch_holds_only_the_orders_that_need_saving(self):
        new, same, changed = order("N"), order("U"), order("B", total="99.00")
        orders = [new, order("T", status="test"), same, order("C", status="cancelled"), changed]

        self.sync({None: [page(orders)]}, saved={"U": order("U"), "B": order("B")})

        self.assertEqual(self.store.batches, [[("N", new), ("B", changed)]])

    def test_page_with_nothing_to_save_makes_no_upsert_many_call(self):
        a, z = order("A"), order("Z")
        nothing_to_save = [
            order("T", status="test"),
            order("U"),  # equal to the stored copy
            order("C", status="cancelled"),
            order("A"),  # duplicate of the first page's A
        ]

        result = self.sync({
            None: [page([a], "c1")],
            "c1": [page(nothing_to_save, "c2")],
            "c2": [page([z])],
        }, saved={"U": order("U")})

        self.assertEqual(self.store.batches, [[("A", a)], [("Z", z)]])
        self.assertEqual(
            result,
            counts(fetched=6, stored=2, skipped=1, unchanged=1, deleted=1, duplicates=1),
        )

    def test_upsert_many_gets_a_list_of_id_order_tuples(self):
        self.sync({None: [page([order("A"), order("B")])]})

        (batch,) = self.store.batches
        self.assertIs(type(batch), list)
        self.assertTrue(all(type(item) is tuple and len(item) == 2 for item in batch))

    def test_upsert_is_never_called(self):
        # A Mock store answers every method, so this checks upsert explicitly.
        a = order("A")
        store = mock.Mock()
        store.get.return_value = None
        client = FakeClient({None: [page([a])]})

        sync_orders(client, store, sleep=lambda seconds: None)

        store.upsert.assert_not_called()
        store.upsert_many.assert_called_once_with([("A", a)])


class DuplicatesTest(SyncTestCase):
    def test_id_already_handled_on_an_earlier_page_is_only_counted(self):
        first, again, b = order("A"), order("A", total="99.00"), order("B")

        result = self.sync({
            None: [page([first], "c1")],
            "c1": [page([again, b])],
        })

        self.assertEqual(self.store.calls, [
            ("get", "A"), ("upsert_many", [("A", first)]),
            ("get", "B"), ("upsert_many", [("B", b)]),
        ])
        self.assertIs(self.store.saved["A"], first)
        self.assertEqual(result, counts(fetched=3, stored=2, duplicates=1))

    def test_id_repeated_on_the_same_page_is_saved_once(self):
        first, again = order("A"), order("A", total="99.00")

        result = self.sync({None: [page([first, again])]})

        self.assertEqual(self.store.calls, [("get", "A"), ("upsert_many", [("A", first)])])
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_first_occurrence_decides_whatever_later_ones_say(self):
        first = order("A")
        later = [
            order("A", status="cancelled"),
            order("A", status="test"),
            order("A", total="99.00"),
        ]

        result = self.sync({
            None: [page([first, later[0]], "c1")],
            "c1": [page(later[1:])],
        })

        self.assertEqual(self.store.calls, [("get", "A"), ("upsert_many", [("A", first)])])
        self.assertEqual(result, counts(fetched=4, stored=1, duplicates=3))

    def test_cancelled_first_occurrence_is_deleted_and_later_ones_are_not_saved(self):
        result = self.sync({
            None: [page([order("A", status="cancelled")], "c1")],
            "c1": [page([order("A")])],
        }, saved={"A": order("A")})

        self.assertEqual(self.store.calls, [("delete", "A")])
        self.assertNotIn("A", self.store.saved)
        self.assertEqual(result, counts(fetched=2, deleted=1, duplicates=1))

    def test_unchanged_first_occurrence_still_makes_later_ones_duplicates(self):
        result = self.sync(
            {None: [page([order("A"), order("A", total="99.00")])]},
            saved={"A": order("A")},
        )

        self.assertEqual(self.store.calls, [("get", "A")])
        self.assertEqual(result, counts(fetched=2, unchanged=1, duplicates=1))

    def test_skipped_test_order_with_an_id_is_that_ids_first_occurrence(self):
        result = self.sync({None: [page([order("A", status="test"), order("A")])]})

        self.assertEqual(self.store.calls, [])
        self.assertEqual(result, counts(fetched=2, skipped=1, duplicates=1))

    def test_test_order_repeating_a_saved_id_is_a_duplicate_not_a_skip(self):
        a = order("A")

        result = self.sync({None: [page([a, order("A", status="test")])]})

        self.assertEqual(self.store.batches, [[("A", a)]])
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_test_orders_without_an_id_are_never_duplicates(self):
        result = self.sync({
            None: [page([{"status": "test"}, {"status": "test"}], "c1")],
            "c1": [page([{"status": "test"}])],
        })

        self.assertEqual(self.store.calls, [])
        self.assertEqual(result, counts(fetched=3, skipped=3))

    def test_ids_are_remembered_per_sync_not_across_syncs(self):
        a = order("A")
        first = self.sync({None: [page([a])]})

        second_client = FakeClient({None: [page([order("A")])]})
        second = sync_orders(second_client, self.store, sleep=self.sleeps.append)

        self.assertEqual(first, counts(fetched=1, stored=1))
        self.assertEqual(second, counts(fetched=1, unchanged=1))
        self.assertEqual(self.store.calls[-1], ("get", "A"))

    def test_counts_add_up_to_fetched(self):
        result = self.sync({
            None: [page([
                order("N"), order("U"), order("T", status="test"),
                order("C", status="cancelled"), order("N"),
            ], "c1")],
            "c1": [page([order("U"), order("C"), order("M"), {"status": "test"}])],
        }, saved={"U": order("U")})

        self.assertEqual(
            result,
            counts(fetched=9, stored=2, skipped=2, unchanged=1, deleted=1, duplicates=3),
        )
        self.assertEqual(result["fetched"], sum(result.values()) - result["fetched"])


class RetryTest(SyncTestCase):
    def test_one_transient_failure_retries_same_cursor_after_sleeping_1(self):
        a = order("A")

        result = self.sync({None: [TransientError(), page([a])]})

        self.assertEqual(self.client.calls, [None, None])
        self.assertEqual(self.sleeps, [1])
        self.assertEqual(self.store.batches, [[("A", a)]])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_two_transient_failures_sleep_1_then_2_and_third_attempt_succeeds(self):
        result = self.sync({
            None: [page([order("A")], "c1")],
            "c1": [TransientError(), TransientError(), page([order("B")])],
        })

        self.assertEqual(self.client.calls, [None, "c1", "c1", "c1"])
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(result, counts(fetched=2, stored=2))

    def test_attempts_are_counted_per_page(self):
        result = self.sync({
            None: [TransientError(), TransientError(), page([order("A")], "c1")],
            "c1": [TransientError(), TransientError(), page([order("B")])],
        })

        self.assertEqual(self.client.calls, [None] * 3 + ["c1"] * 3)
        self.assertEqual(self.sleeps, [1, 2, 1, 2])
        self.assertEqual(result, counts(fetched=2, stored=2))

    def test_three_failures_on_first_page_raise_sync_failed_with_cursor_none(self):
        last = TransientError("third")

        with self.assertRaises(SyncFailed) as caught:
            self.sync({None: [TransientError(), TransientError(), last]})

        self.assertIsNone(caught.exception.cursor)
        self.assertIs(caught.exception.__cause__, last)
        self.assertEqual(self.client.calls, [None, None, None])
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(self.store.calls, [])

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
        self.assertEqual(self.store.batches, [[("A", a)]])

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
