import inspect
import time
import unittest

from order_sync import SyncFailed, TransientError, sync_orders


class FakeClient:
    """Scripted client.

    ``script`` maps a cursor to a list of outcomes, one per call with that
    cursor. An outcome is either a page dict (returned) or an exception
    instance (raised). Every call is recorded in ``calls``.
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
    """In-memory store.

    ``saved`` maps order id to the stored order (optionally pre-populated).
    Every call is recorded, in order, in ``log`` as ``("get", id)``,
    ``("upsert", id, order)`` or ``("delete", id)``.
    """

    def __init__(self, saved=None):
        self.saved = dict(saved or {})
        self.log = []

    @property
    def upserts(self):
        return [(entry[1], entry[2]) for entry in self.log if entry[0] == "upsert"]

    @property
    def deletes(self):
        return [entry[1] for entry in self.log if entry[0] == "delete"]

    def get(self, order_id):
        self.log.append(("get", order_id))
        return self.saved.get(order_id)

    def upsert(self, order_id, order):
        self.log.append(("upsert", order_id, order))
        self.saved[order_id] = order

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


def counts(fetched=0, stored=0, unchanged=0, deleted=0, skipped=0):
    """The full result dict sync_orders is expected to return."""
    return {
        "fetched": fetched,
        "stored": stored,
        "unchanged": unchanged,
        "deleted": deleted,
        "skipped": skipped,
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

    def test_upsert_receives_the_order_dict_itself(self):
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
        self.assertEqual(self.store.upserts, [])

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

    def test_get_is_called_before_upsert_for_a_new_order(self):
        a = order("A1")
        store = FakeStore()
        client = FakeClient({None: [page([a])]})

        result = sync_orders(client, store, sleep=self.sleep)

        self.assertEqual(store.log, [("get", "A1"), ("upsert", "A1", a)])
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

        self.assertEqual(store.log, [("get", "A1"), ("upsert", "A1", new)])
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
            ("get", "A1"),
            ("get", "A2"), ("upsert", "A2", b),
            ("get", "A3"), ("upsert", "A3", c),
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
            ("get", "A1"), ("upsert", "A1", stored),
            ("delete", "C1"),
            ("get", "A2"),
            ("delete", "C2"),
        ])
        self.assertEqual(
            result, counts(fetched=5, stored=1, unchanged=1, deleted=2, skipped=1)
        )
        self.assertEqual(store.saved, {"A1": stored, "A2": same})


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

    def test_upsert_errors_propagate(self):
        class BrokenStore(FakeStore):
            def upsert(self, order_id, order):
                raise RuntimeError("disk full")

        client = FakeClient({None: [page([order("A1")])]})

        with self.assertRaises(RuntimeError):
            sync_orders(client, BrokenStore(), sleep=self.sleep)

        self.assertEqual(client.calls, [None])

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
