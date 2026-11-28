import inspect
import time
import unittest
from unittest import mock

from order_sync import SyncFailed, TransientError, sync_orders


class FakeClient:
    """Scripted client.

    ``script`` maps a cursor to a list of outcomes, one per call with that
    cursor. An outcome is either a page dict (returned) or an exception
    instance (raised). Every call is recorded in ``calls``. If a shared
    ``log`` list is given (e.g. a FakeStore's), each call is also appended
    to it as ``("list_orders", cursor)`` so fetches and store calls can be
    checked in their relative order.
    """

    def __init__(self, script, log=None):
        self.script = {cursor: list(outcomes) for cursor, outcomes in script.items()}
        self.calls = []
        self.log = log

    def list_orders(self, cursor):
        self.calls.append(cursor)
        if self.log is not None:
            self.log.append(("list_orders", cursor))
        outcomes = self.script.get(cursor)
        if not outcomes:
            raise AssertionError("unexpected list_orders call with cursor %r" % (cursor,))
        outcome = outcomes.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome


class FakeStore:
    """In-memory store.

    ``saved`` maps order id to the stored order (optionally pre-populated).
    Every call is recorded, in order, in ``log`` as ``("get", id)``,
    ``("upsert_many", [(id, order), ...])`` or ``("delete", id)``.

    ``upsert_many`` insists on a list, as the interface documents, and logs
    a copy of it. ``upsert`` must no longer be used, so calling it fails
    the test.
    """

    def __init__(self, saved=None):
        self.saved = dict(saved or {})
        self.log = []

    @property
    def batches(self):
        """The items list of each upsert_many call, in call order."""
        return [entry[1] for entry in self.log if entry[0] == "upsert_many"]

    @property
    def upserts(self):
        """Every (id, order) pair saved, across all batches, in order."""
        return [item for batch in self.batches for item in batch]

    @property
    def deletes(self):
        return [entry[1] for entry in self.log if entry[0] == "delete"]

    def get(self, order_id):
        self.log.append(("get", order_id))
        return self.saved.get(order_id)

    def upsert_many(self, items):
        if not isinstance(items, list):
            raise AssertionError("upsert_many expects a list, got %r" % (type(items),))
        self.log.append(("upsert_many", list(items)))
        for order_id, order in items:
            self.saved[order_id] = order

    def upsert(self, order_id, order):
        raise AssertionError(
            "upsert(%r) called; orders must be saved with upsert_many" % (order_id,)
        )

    def delete(self, order_id):
        self.log.append(("delete", order_id))
        self.saved.pop(order_id, None)


class FakeSleep:
    def __init__(self):
        self.calls = []

    def __call__(self, seconds):
        self.calls.append(seconds)


def page(orders, next_cursor=None):
    return {"orders": orders, "next_cursor": next_cursor}


def order(order_id, status="paid", total="12.00"):
    return {"id": order_id, "status": status, "total": total}


def counts(fetched=0, stored=0, unchanged=0, deleted=0, skipped=0, duplicates=0):
    """The full result dict sync_orders is expected to return."""
    return {
        "fetched": fetched,
        "stored": stored,
        "unchanged": unchanged,
        "deleted": deleted,
        "skipped": skipped,
        "duplicates": duplicates,
    }


class SyncOrdersPagingTest(unittest.TestCase):
    def setUp(self):
        self.store = FakeStore()
        self.sleep = FakeSleep()

    def test_single_page_stores_all_orders(self):
        a, b = order("A1"), order("A2", status="shipped")
        client = FakeClient({None: [page([a, b])]})

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(result, counts(fetched=2, stored=2))
        self.assertEqual(client.calls, [None])
        self.assertEqual(self.store.upserts, [("A1", a), ("A2", b)])
        self.assertEqual(self.sleep.calls, [])

    def test_upsert_many_receives_the_order_dict_itself(self):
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
        self.assertEqual(result, counts(fetched=3, stored=3))

    def test_empty_result(self):
        client = FakeClient({None: [page([])]})

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(result, counts())
        self.assertEqual(self.store.log, [])

    def test_empty_page_in_the_middle_does_not_stop_paging(self):
        a = order("A1")
        client = FakeClient({
            None: [page([], "c2")],
            "c2": [page([a], None)],
        })

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(client.calls, [None, "c2"])
        self.assertEqual(result, counts(fetched=1, stored=1))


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

        self.assertEqual(result, counts(fetched=4, stored=2, skipped=2))
        self.assertEqual(self.store.upserts, [("A1", a), ("A2", b)])

    def test_page_of_only_test_orders(self):
        client = FakeClient({None: [page([order("T1", "test"), order("T2", "test")])]})

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(result, counts(fetched=2, skipped=2))
        # Skipped orders are not looked up, saved or deleted.
        self.assertEqual(self.store.log, [])

    def test_test_order_is_skipped_even_if_a_stored_copy_exists(self):
        t = order("T1", status="test")
        store = FakeStore(saved={"T1": order("T1", status="paid")})
        client = FakeClient({None: [page([t])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(result, counts(fetched=1, skipped=1))
        self.assertEqual(store.log, [])
        self.assertEqual(store.saved, {"T1": order("T1", status="paid")})


class SyncOrdersUnchangedTest(unittest.TestCase):
    def setUp(self):
        self.sleep = FakeSleep()

    def test_get_is_called_before_saving_a_new_order(self):
        a = order("A1")
        store = FakeStore()
        client = FakeClient({None: [page([a])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [("get", "A1"), ("upsert_many", [("A1", a)])])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_equal_stored_order_is_not_upserted(self):
        a = order("A1")
        # An equal but distinct dict: comparison must be by value.
        store = FakeStore(saved={"A1": dict(a)})
        client = FakeClient({None: [page([a])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [("get", "A1")])
        self.assertEqual(result, counts(fetched=1, unchanged=1))

    def test_changed_stored_order_is_upserted(self):
        new = order("A1", status="shipped", total="15.00")
        store = FakeStore(saved={"A1": order("A1", status="paid", total="12.00")})
        client = FakeClient({None: [page([new])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [("get", "A1"), ("upsert_many", [("A1", new)])])
        self.assertEqual(store.saved["A1"], new)
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_stored_order_with_extra_field_counts_as_changed(self):
        new = order("A1")
        old = dict(new, note="gift")
        store = FakeStore(saved={"A1": old})
        client = FakeClient({None: [page([new])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.upserts, [("A1", new)])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_unchanged_and_stored_are_counted_separately_across_pages(self):
        a, b, c = order("A1"), order("A2"), order("A3", total="9.99")
        store = FakeStore(saved={"A1": dict(a), "A3": order("A3", total="1.00")})
        client = FakeClient({
            None: [page([a, b], "c2")],
            "c2": [page([c], None)],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [
            ("get", "A1"), ("get", "A2"), ("upsert_many", [("A2", b)]),
            ("get", "A3"), ("upsert_many", [("A3", c)]),
        ])
        self.assertEqual(result, counts(fetched=3, stored=2, unchanged=1))

    def test_all_unchanged_means_nothing_stored(self):
        a, b = order("A1"), order("A2")
        store = FakeStore(saved={"A1": dict(a), "A2": dict(b)})
        client = FakeClient({None: [page([a, b])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.upserts, [])
        self.assertEqual(result, counts(fetched=2, unchanged=2))


class SyncOrdersCancelledTest(unittest.TestCase):
    def setUp(self):
        self.sleep = FakeSleep()

    def test_cancelled_order_is_deleted_not_saved(self):
        c = order("C1", status="cancelled")
        store = FakeStore(saved={"C1": order("C1", status="paid")})
        client = FakeClient({None: [page([c])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [("delete", "C1")])
        self.assertEqual(store.saved, {})
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancelled_order_not_in_store_is_still_deleted(self):
        store = FakeStore()
        client = FakeClient({None: [page([order("C1", status="cancelled")])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [("delete", "C1")])
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancelled_order_equal_to_stored_copy_is_still_deleted(self):
        c = order("C1", status="cancelled")
        store = FakeStore(saved={"C1": dict(c)})
        client = FakeClient({None: [page([c])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.deletes, ["C1"])
        self.assertEqual(store.upserts, [])
        self.assertEqual(store.saved, {})
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_mixed_pages_count_every_outcome(self):
        stored = order("A1")
        same = order("A2", status="shipped")
        cancelled1 = order("C1", status="cancelled")
        test = order("T1", status="test")
        cancelled2 = order("C2", status="cancelled")
        store = FakeStore(saved={"A2": dict(same), "C1": order("C1")})
        client = FakeClient({
            None: [page([stored, cancelled1, test], "c2")],
            "c2": [page([same, cancelled2], None)],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [
            # Page 1: deletes happen in place, the save comes at page end.
            ("get", "A1"), ("delete", "C1"), ("upsert_many", [("A1", stored)]),
            # Page 2: nothing to save, so no upsert_many.
            ("get", "A2"), ("delete", "C2"),
        ])
        self.assertEqual(
            result, counts(fetched=5, stored=1, unchanged=1, deleted=2, skipped=1)
        )
        self.assertEqual(store.saved, {"A1": stored, "A2": same})


class SyncOrdersBatchingTest(unittest.TestCase):
    def setUp(self):
        self.sleep = FakeSleep()

    def test_one_upsert_many_call_per_page_in_page_order(self):
        a, b, c = order("A1"), order("A2"), order("A3", status="shipped")
        d, e = order("A4"), order("A5")
        client = FakeClient({
            None: [page([a, b, c], "c2")],
            "c2": [page([d, e], None)],
        })
        store = FakeStore()

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.batches, [
            [("A1", a), ("A2", b), ("A3", c)],
            [("A4", d), ("A5", e)],
        ])
        self.assertEqual(result, counts(fetched=5, stored=5))

    def test_batch_holds_only_the_orders_to_save_in_page_order(self):
        new1 = order("A1")
        same = order("A2")
        cancelled = order("C1", status="cancelled")
        test = order("T1", status="test")
        changed = order("A3", total="99.00")
        new2 = order("A4")
        store = FakeStore(saved={"A2": dict(same), "A3": order("A3")})
        client = FakeClient({
            None: [page([new1, same, cancelled, test, changed, new2])],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.batches, [[("A1", new1), ("A3", changed), ("A4", new2)]])
        self.assertEqual(
            result, counts(fetched=6, stored=3, unchanged=1, deleted=1, skipped=1)
        )

    def test_page_is_saved_after_its_orders_and_before_the_next_fetch(self):
        a, b, c = order("A1"), order("A2"), order("A3")
        store = FakeStore()
        client = FakeClient(
            {None: [page([a, b], "c2")], "c2": [page([c], None)]},
            log=store.log,
        )

        sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [
            ("list_orders", None),
            ("get", "A1"), ("get", "A2"), ("upsert_many", [("A1", a), ("A2", b)]),
            ("list_orders", "c2"),
            ("get", "A3"), ("upsert_many", [("A3", c)]),
        ])

    def test_items_are_a_list_of_tuples(self):
        captured = []

        class CapturingStore(FakeStore):
            def upsert_many(self, items):
                captured.append(items)
                super().upsert_many(items)

        a = order("A1")
        client = FakeClient({None: [page([a])]})

        sync_orders(client, CapturingStore(), sleep=self.sleep)

        self.assertEqual(len(captured), 1)
        self.assertIs(type(captured[0]), list)
        self.assertEqual([type(item) for item in captured[0]], [tuple])
        self.assertEqual(captured[0], [("A1", a)])

    def test_no_upsert_many_for_a_page_with_nothing_to_save(self):
        kept = order("K1")
        cases = {
            "empty page": [],
            "only unchanged": [kept],
            "only test orders": [order("T1", status="test")],
            "only cancelled": [order("C1", status="cancelled")],
            "only duplicates of the first page": [order("D1"), order("D1", "shipped")],
        }
        for name, orders in cases.items():
            with self.subTest(name):
                store = FakeStore(saved={"K1": dict(kept)})
                d1 = order("D1")
                client = FakeClient({
                    None: [page([d1], "c2")],
                    "c2": [page(orders, "c3")],
                    "c3": [page([order("A9")], None)],
                })

                sync_orders(client, store, sleep=self.sleep)

                # Pages 1 and 3 each save one order; page 2 saves nothing.
                self.assertEqual(store.batches, [[("D1", d1)], [("A9", order("A9"))]])

    def test_stored_counts_every_item_passed_to_upsert_many(self):
        client = FakeClient({
            None: [page([order("A1"), order("A2"), order("A3")], "c2")],
            "c2": [page([order("A4")], None)],
        })
        store = FakeStore()

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(result["stored"], len(store.upserts))
        self.assertEqual(result["stored"], 4)

    def test_earlier_pages_are_saved_when_a_later_page_fails(self):
        a = order("A1")
        store = FakeStore()
        client = FakeClient({
            None: [page([a], "c2")],
            "c2": [TransientError()] * 3,
        })

        with self.assertRaises(SyncFailed):
            sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.batches, [[("A1", a)]])

    def test_upsert_is_never_called(self):
        # Independent of FakeStore: a plain mock records any upsert call.
        store = mock.Mock()
        store.get.return_value = None
        a, b = order("A1"), order("A2")
        client = FakeClient({None: [page([a, b])]})

        sync_orders(client, store, sleep=self.sleep)

        store.upsert.assert_not_called()
        store.upsert_many.assert_called_once_with([("A1", a), ("A2", b)])


class SyncOrdersDuplicatesTest(unittest.TestCase):
    def setUp(self):
        self.sleep = FakeSleep()

    def test_repeat_on_a_later_page_is_counted_not_processed(self):
        first = order("A1", total="12.00")
        repeat = order("A1", total="15.00")
        store = FakeStore()
        client = FakeClient({
            None: [page([first], "c2")],
            "c2": [page([repeat], None)],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        # The repeat is not looked up or saved: the first occurrence wins.
        self.assertEqual(store.log, [("get", "A1"), ("upsert_many", [("A1", first)])])
        self.assertIs(store.saved["A1"], first)
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_identical_repeat_is_a_duplicate_not_unchanged(self):
        a = order("A1")
        store = FakeStore()
        client = FakeClient({
            None: [page([a], "c2")],
            "c2": [page([dict(a)], None)],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_repeat_on_the_same_page_is_saved_once(self):
        first = order("A1")
        repeat = order("A1", status="shipped")
        b = order("A2")
        store = FakeStore()
        client = FakeClient({None: [page([first, b, repeat])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [
            ("get", "A1"), ("get", "A2"),
            ("upsert_many", [("A1", first), ("A2", b)]),
        ])
        self.assertEqual(result, counts(fetched=3, stored=2, duplicates=1))

    def test_every_later_occurrence_counts_as_a_duplicate(self):
        store = FakeStore()
        client = FakeClient({
            None: [page([order("A1"), order("A1")], "c2")],
            "c2": [page([order("A1"), order("A2"), order("A1")], None)],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.upserts, [("A1", order("A1")), ("A2", order("A2"))])
        self.assertEqual(result, counts(fetched=5, stored=2, duplicates=3))

    def test_repeat_of_an_unchanged_order_is_looked_up_only_once(self):
        a = order("A1")
        store = FakeStore(saved={"A1": dict(a)})
        client = FakeClient({
            None: [page([a], "c2")],
            "c2": [page([order("A1", total="20.00")], None)],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [("get", "A1")])
        self.assertEqual(store.saved, {"A1": a})
        self.assertEqual(result, counts(fetched=2, unchanged=1, duplicates=1))

    def test_later_cancellation_of_a_saved_order_is_ignored(self):
        a = order("A1")
        store = FakeStore()
        client = FakeClient({
            None: [page([a], "c2")],
            "c2": [page([order("A1", status="cancelled")], None)],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.deletes, [])
        self.assertEqual(store.saved, {"A1": a})
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_repeat_of_a_cancelled_order_is_not_saved_or_deleted_again(self):
        store = FakeStore(saved={"C1": order("C1")})
        client = FakeClient({
            None: [page([order("C1", status="cancelled")], "c2")],
            "c2": [page([order("C1", status="paid"), order("C1", status="cancelled")], None)],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [("delete", "C1")])
        self.assertEqual(store.saved, {})
        self.assertEqual(result, counts(fetched=3, deleted=1, duplicates=2))

    def test_repeat_of_a_skipped_test_order_is_a_duplicate(self):
        # The id was already handled (by skipping it), so a later non-test
        # occurrence is not processed either.
        store = FakeStore()
        client = FakeClient({
            None: [page([order("T1", status="test")], "c2")],
            "c2": [page([order("T1", status="paid"), order("T1", status="test")], None)],
        })

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [])
        self.assertEqual(result, counts(fetched=3, skipped=1, duplicates=2))

    def test_mixed_sync_full_log_and_counts(self):
        new = order("A1")
        same = order("A2")
        cancelled = order("C1", status="cancelled")
        test = order("T1", status="test")
        store = FakeStore(saved={"A2": dict(same), "C1": order("C1")})
        client = FakeClient(
            {
                None: [page([new, same, cancelled, test], "c2")],
                "c2": [page([order("A2", total="1.00"), order("A3"), new], "c3")],
                "c3": [page([test, cancelled, order("A3")], None)],
            },
            log=store.log,
        )

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [
            ("list_orders", None),
            ("get", "A1"), ("get", "A2"), ("delete", "C1"),
            ("upsert_many", [("A1", new)]),
            ("list_orders", "c2"),
            ("get", "A3"), ("upsert_many", [("A3", order("A3"))]),
            ("list_orders", "c3"),
        ])
        self.assertEqual(result, counts(
            fetched=10, stored=2, unchanged=1, deleted=1, skipped=1, duplicates=5
        ))
        self.assertEqual(
            result["fetched"],
            sum(v for k, v in result.items() if k != "fetched"),
        )

    def test_duplicates_are_tracked_per_sync(self):
        a = order("A1")
        store = FakeStore()
        script = {None: [page([a], "c2")], "c2": [page([dict(a)], None)]}

        first = sync_orders(FakeClient(script), store, sleep=self.sleep)
        second = sync_orders(FakeClient(script), store, sleep=self.sleep)

        self.assertEqual(first, counts(fetched=2, stored=1, duplicates=1))
        # A new sync handles A1 again (now unchanged); it is not a duplicate
        # of the previous sync.
        self.assertEqual(second, counts(fetched=2, unchanged=1, duplicates=1))
        self.assertEqual(store.log.count(("get", "A1")), 2)

    def test_retried_page_orders_are_not_duplicates(self):
        a = order("A1")
        store = FakeStore()
        client = FakeClient({None: [TransientError(), TransientError(), page([a])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(result, counts(fetched=1, stored=1))
        self.assertEqual(store.batches, [[("A1", a)]])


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
        self.assertEqual(result, counts(fetched=1, stored=1))
        self.assertEqual(self.store.upserts, [("A1", a)])

    def test_two_transient_failures_then_success(self):
        client = FakeClient({
            None: [page([order("A1")], "c2")],
            "c2": [TransientError(), TransientError(), page([order("A2")])],
        })

        result = sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(client.calls, [None, "c2", "c2", "c2"])
        self.assertEqual(self.sleep.calls, [1, 2])
        self.assertEqual(result, counts(fetched=2, stored=2))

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
        self.assertEqual(result, counts(fetched=2, stored=2))

    def test_non_transient_errors_are_not_retried(self):
        client = FakeClient({None: [ValueError("bad"), page([])]})

        with self.assertRaises(ValueError):
            sync_orders(client, self.store, sleep=self.sleep)

        self.assertEqual(client.calls, [None])
        self.assertEqual(self.sleep.calls, [])

    def test_upsert_many_errors_propagate_and_stop_paging(self):
        class BrokenStore(FakeStore):
            def upsert_many(self, items):
                raise RuntimeError("disk full")

        client = FakeClient({
            None: [page([order("A1")], "c2")],
            "c2": [page([order("A2")], None)],
        })

        with self.assertRaises(RuntimeError):
            sync_orders(client, BrokenStore(), sleep=self.sleep)

        self.assertEqual(client.calls, [None])
        self.assertEqual(self.sleep.calls, [])

    def test_get_errors_propagate(self):
        class BrokenStore(FakeStore):
            def get(self, order_id):
                raise RuntimeError("read failed")

        store = BrokenStore()
        client = FakeClient({None: [page([order("A1")])]})

        with self.assertRaises(RuntimeError):
            sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.upserts, [])
        self.assertEqual(self.sleep.calls, [])

    def test_delete_errors_propagate(self):
        class BrokenStore(FakeStore):
            def delete(self, order_id):
                raise RuntimeError("delete failed")

        client = FakeClient({None: [page([order("C1", status="cancelled")])]})

        with self.assertRaises(RuntimeError):
            sync_orders(client, BrokenStore(), sleep=self.sleep)

        self.assertEqual(self.sleep.calls, [])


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
