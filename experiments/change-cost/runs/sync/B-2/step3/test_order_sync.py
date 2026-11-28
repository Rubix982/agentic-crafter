import inspect
import time
import unittest

from order_sync import SyncFailed, TransientError, sync_orders


def chain(*orders_per_page):
    """Pages keyed by cursor: the first under None, the rest under "c1", "c2", ..."""
    cursors = [None] + [f"c{i}" for i in range(1, len(orders_per_page))]
    next_cursors = cursors[1:] + [None]
    return {
        cursor: {"orders": orders, "next_cursor": next_cursor}
        for cursor, orders, next_cursor in zip(cursors, orders_per_page, next_cursors)
    }


def order(order_id, status="paid", total="12.00"):
    return {"id": order_id, "status": status, "total": total}


def counts(*, fetched=0, stored=0, skipped=0, unchanged=0, deleted=0, duplicates=0):
    """The full dict sync_orders returns; every key is listed, so extra or missing keys fail."""
    return {"fetched": fetched, "stored": stored, "skipped": skipped,
            "unchanged": unchanged, "deleted": deleted, "duplicates": duplicates}


class FakeClient:
    """Serves pages by cursor; raises TransientError `failures[cursor]` times first."""

    def __init__(self, pages, failures=None):
        self.pages = pages
        self.failures = dict(failures or {})
        self.calls = []

    def list_orders(self, cursor):
        self.calls.append(cursor)
        if self.failures.get(cursor, 0) > 0:
            self.failures[cursor] -= 1
            raise TransientError(f"temporary failure at {cursor!r}")
        return self.pages[cursor]


class FakeStore:
    """Holds saved orders by id, starting from `saved`; records every call, in order, in `calls`.

    `upsert` still exists on the real store but must no longer be called, so here it fails the test.
    """

    def __init__(self, saved=None):
        self.saved = dict(saved or {})
        self.calls = []

    def get(self, order_id):
        self.calls.append(("get", order_id))
        return self.saved.get(order_id)

    def upsert(self, order_id, order):
        raise AssertionError(f"upsert({order_id!r}) called; orders must be saved with upsert_many")

    def upsert_many(self, items):
        if not isinstance(items, list):
            raise AssertionError(f"upsert_many expects a list, got {type(items).__name__}")
        items = list(items)  # a copy, so later changes to the caller's list cannot alter the record
        self.calls.append(("upsert_many", items))
        for order_id, order in items:
            self.saved[order_id] = order

    def delete(self, order_id):
        self.calls.append(("delete", order_id))
        self.saved.pop(order_id, None)

    @property
    def batches(self):
        """The items of each upsert_many call, one list per call."""
        return [call[1] for call in self.calls if call[0] == "upsert_many"]

    @property
    def upserts(self):
        """Every (order_id, order) saved, across all upsert_many calls, in order."""
        return [item for batch in self.batches for item in batch]

    @property
    def deletes(self):
        return [call[1] for call in self.calls if call[0] == "delete"]


class SyncTestCase(unittest.TestCase):
    def sync(self, client, saved=None):
        self.store = FakeStore(saved)
        self.sleeps = []
        return sync_orders(client, self.store, sleep=self.sleeps.append)


class TestPaging(SyncTestCase):
    def test_single_page_stores_every_order(self):
        a, b = order("A1"), order("A2", status="shipped")
        client = FakeClient(chain([a, b]))

        result = self.sync(client)

        self.assertEqual(result, {"fetched": 2, "stored": 2, "skipped": 0, "unchanged": 0,
                                  "deleted": 0, "duplicates": 0})
        self.assertEqual(self.store.batches, [[("A1", a), ("A2", b)]])
        self.assertEqual(client.calls, [None])

    def test_fetches_every_page_in_order(self):
        a, b, c = order("A1"), order("B1"), order("C1")
        client = FakeClient(chain([a], [b], [c]))

        result = self.sync(client)

        self.assertEqual(client.calls, [None, "c1", "c2"])
        self.assertEqual(self.store.batches, [[("A1", a)], [("B1", b)], [("C1", c)]])
        self.assertEqual(result, counts(fetched=3, stored=3))

    def test_upserts_the_order_dict_as_received(self):
        a = order("A17", total="99.50")
        self.sync(FakeClient(chain([a])))

        self.assertIs(self.store.upserts[0][1], a)
        self.assertEqual(a, {"id": "A17", "status": "paid", "total": "99.50"})

    def test_empty_pages_are_followed_and_counted_as_zero(self):
        a = order("B1")
        client = FakeClient(chain([], [a], []))

        result = self.sync(client)

        self.assertEqual(client.calls, [None, "c1", "c2"])
        self.assertEqual(self.store.batches, [[("B1", a)]])  # no upsert_many for the empty pages
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_no_orders_at_all(self):
        result = self.sync(FakeClient(chain([])))

        self.assertEqual(result, counts())
        self.assertEqual(self.store.calls, [])

    def test_no_sleep_when_nothing_fails(self):
        self.sync(FakeClient(chain([order("A1")], [order("B1")])))

        self.assertEqual(self.sleeps, [])


class TestSkipping(SyncTestCase):
    def test_test_orders_are_skipped_and_counted(self):
        paid, test1, test2 = order("A1"), order("T1", status="test"), order("T2", status="test")
        client = FakeClient(chain([paid, test1], [test2]))

        result = self.sync(client)

        self.assertEqual(result, counts(fetched=3, stored=1, skipped=2))
        self.assertEqual(self.store.batches, [[("A1", paid)]])  # none for the page of only a test order

    def test_skipped_orders_never_reach_the_store(self):
        self.sync(FakeClient(chain([order("T1", status="test")])), saved={"T1": order("T1")})

        self.assertEqual(self.store.calls, [])

    def test_only_the_exact_status_test_is_skipped(self):
        others = [order("A1", status="Test"), order("A2", status="testing"), order("A3", status="refunded")]

        result = self.sync(FakeClient(chain(others)))

        self.assertEqual(result, counts(fetched=3, stored=3))


class TestUnchanged(SyncTestCase):
    def test_order_equal_to_the_saved_one_is_not_upserted(self):
        a = order("A1")
        saved_copy = order("A1")  # equal but a different object, as a real store would return

        result = self.sync(FakeClient(chain([a])), saved={"A1": saved_copy})

        self.assertIsNot(saved_copy, a)
        self.assertEqual(self.store.calls, [("get", "A1")])
        self.assertEqual(result, counts(fetched=1, unchanged=1))

    def test_get_is_called_before_upsert_many_with_the_order_id(self):
        a = order("A1")

        self.sync(FakeClient(chain([a])))

        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", [("A1", a)])])

    def test_order_not_in_the_store_is_stored(self):
        a = order("A1")

        result = self.sync(FakeClient(chain([a])), saved={"B9": order("B9")})

        self.assertEqual(self.store.upserts, [("A1", a)])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_order_differing_from_the_saved_one_is_stored(self):
        newer = order("A1", status="shipped", total="15.00")

        result = self.sync(FakeClient(chain([newer])), saved={"A1": order("A1")})

        self.assertEqual(self.store.upserts, [("A1", newer)])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_saved_order_with_an_extra_field_is_not_equal(self):
        a = order("A1")
        saved = dict(order("A1"), note="gift")

        result = self.sync(FakeClient(chain([a])), saved={"A1": saved})

        self.assertEqual(self.store.upserts, [("A1", a)])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_stored_counts_only_orders_passed_to_upsert_many(self):
        same, changed, new = order("A1"), order("A2", total="20.00"), order("A3")
        saved = {"A1": order("A1"), "A2": order("A2")}

        result = self.sync(FakeClient(chain([same, changed], [new])), saved=saved)

        self.assertEqual(self.store.batches, [[("A2", changed)], [("A3", new)]])
        self.assertEqual(result, counts(fetched=3, stored=2, unchanged=1))
        self.assertEqual(result["stored"], len(self.store.upserts))


class TestDeleting(SyncTestCase):
    def test_cancelled_order_is_deleted_and_not_saved(self):
        cancelled = order("A1", status="cancelled")

        result = self.sync(FakeClient(chain([cancelled])), saved={"A1": order("A1")})

        self.assertEqual(self.store.calls, [("delete", "A1")])  # no get, no upsert
        self.assertNotIn("A1", self.store.saved)
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancelled_order_not_in_the_store_is_still_deleted(self):
        result = self.sync(FakeClient(chain([order("A1", status="cancelled")])))

        self.assertEqual(self.store.deletes, ["A1"])
        self.assertEqual(result, counts(fetched=1, deleted=1))

    def test_cancelled_orders_on_every_page_are_deleted_in_order(self):
        pages = chain([order("A1", status="cancelled"), order("A2")], [order("B1", status="cancelled")])

        result = self.sync(FakeClient(pages))

        self.assertEqual(self.store.deletes, ["A1", "B1"])
        self.assertEqual([order_id for order_id, _ in self.store.upserts], ["A2"])
        self.assertEqual(result, counts(fetched=3, stored=1, deleted=2))

    def test_only_the_exact_status_cancelled_is_deleted(self):
        others = [order("A1", status="Cancelled"), order("A2", status="canceled"), order("A3", status="cancelled ")]

        result = self.sync(FakeClient(chain(others)))

        self.assertEqual(self.store.deletes, [])
        self.assertEqual(result, counts(fetched=3, stored=3))


class TestCounts(SyncTestCase):
    def test_every_outcome_counted_across_pages(self):
        pages = chain(
            [order("A1"), order("T1", status="test"), order("X1", status="cancelled")],
            [order("T2", status="test"), order("U1"), order("A1", total="1.00")],
            [order("C1"), order("X2", status="cancelled"), order("U2"), order("T1"), order("X1")],
        )
        saved = {"U1": order("U1"), "U2": order("U2"), "X1": order("X1")}

        result = self.sync(FakeClient(pages), saved=saved)

        self.assertEqual(result, counts(fetched=11, stored=2, skipped=2, unchanged=2, deleted=2, duplicates=3))
        outcomes = (result["stored"] + result["skipped"] + result["unchanged"]
                    + result["deleted"] + result["duplicates"])
        self.assertEqual(result["fetched"], outcomes)


class TestBatching(SyncTestCase):
    def test_a_page_is_saved_with_one_upsert_many_after_its_gets_and_deletes(self):
        new1, test, same, cancelled, new2 = (order("A1"), order("T1", status="test"), order("A2"),
                                             order("X1", status="cancelled"), order("A3"))
        client = FakeClient(chain([new1, test, same, cancelled, new2]))

        result = self.sync(client, saved={"A2": order("A2")})

        self.assertEqual(self.store.calls, [
            ("get", "A1"), ("get", "A2"), ("delete", "X1"), ("get", "A3"),
            ("upsert_many", [("A1", new1), ("A3", new2)]),
        ])
        self.assertEqual(result, counts(fetched=5, stored=2, skipped=1, unchanged=1, deleted=1))

    def test_one_upsert_many_per_page_in_page_order(self):
        a1, a2, b1, b2, b3 = order("A1"), order("A2"), order("B1"), order("B2"), order("B3")
        client = FakeClient(chain([a1, a2], [b1, b2, b3]))

        result = self.sync(client)

        self.assertEqual(self.store.batches, [[("A1", a1), ("A2", a2)], [("B1", b1), ("B2", b2), ("B3", b3)]])
        self.assertEqual(result["stored"], len(self.store.upserts))

    def test_no_upsert_many_for_a_page_with_nothing_to_save(self):
        skipped_deleted_unchanged = [order("T1", status="test"), order("X1", status="cancelled"), order("U1")]
        b = order("B1")
        only_a_duplicate = [order("B1", total="2.00")]
        client = FakeClient(chain(skipped_deleted_unchanged, [b], only_a_duplicate))

        result = self.sync(client, saved={"U1": order("U1")})

        self.assertEqual(self.store.batches, [[("B1", b)]])
        self.assertEqual(result, counts(fetched=5, stored=1, skipped=1, unchanged=1, deleted=1, duplicates=1))

    def test_each_page_is_saved_before_the_next_is_fetched(self):
        a = order("A1")
        store = FakeStore()
        pages = chain([a], [order("B1")])

        class RecordingClient(FakeClient):
            def list_orders(self, cursor):
                store.calls.append(("list_orders", cursor))
                return super().list_orders(cursor)

        sync_orders(RecordingClient(pages), store, sleep=lambda seconds: None)

        self.assertEqual([call[0] for call in store.calls],
                         ["list_orders", "get", "upsert_many", "list_orders", "get", "upsert_many"])


class TestDuplicates(SyncTestCase):
    def test_repeat_on_a_later_page_is_only_counted(self):
        first, again = order("A1"), order("A1", total="99.00")
        client = FakeClient(chain([first], [again]))

        result = self.sync(client)

        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", [("A1", first)])])
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_repeat_on_the_same_page_is_only_counted(self):
        first, again = order("A1"), order("A1", total="99.00")

        result = self.sync(FakeClient(chain([first, again])))

        self.assertEqual(self.store.calls, [("get", "A1"), ("upsert_many", [("A1", first)])])
        self.assertEqual(result, counts(fetched=2, stored=1, duplicates=1))

    def test_every_later_occurrence_is_counted(self):
        pages = chain([order("A1")], [order("A1"), order("B1")], [order("A1"), order("B1")])

        result = self.sync(FakeClient(pages))

        self.assertEqual([order_id for order_id, _ in self.store.upserts], ["A1", "B1"])
        self.assertEqual(result, counts(fetched=5, stored=2, duplicates=3))

    def test_the_first_occurrence_decides_whatever_the_later_status(self):
        cases = [
            # (first occurrence, later occurrence, saved before, expected store calls, expected counts)
            (order("A1", status="test"), order("A1"), {}, [], counts(fetched=2, skipped=1, duplicates=1)),
            (order("A1", status="cancelled"), order("A1"), {},
             [("delete", "A1")], counts(fetched=2, deleted=1, duplicates=1)),
            (order("A1"), order("A1", status="cancelled"), {},
             [("get", "A1"), ("upsert_many", [("A1", order("A1"))])], counts(fetched=2, stored=1, duplicates=1)),
            (order("A1"), order("A1", total="50.00"), {"A1": order("A1")},
             [("get", "A1")], counts(fetched=2, unchanged=1, duplicates=1)),
        ]
        for first, later, saved, expected_calls, expected_counts in cases:
            with self.subTest(first=first, later=later):
                result = self.sync(FakeClient(chain([first], [later])), saved=saved)

                self.assertEqual(self.store.calls, expected_calls)
                self.assertEqual(result, expected_counts)

    def test_ids_seen_in_one_sync_are_forgotten_by_the_next(self):
        a = order("A1")
        store = FakeStore()

        first = sync_orders(FakeClient(chain([a])), store, sleep=lambda seconds: None)
        second = sync_orders(FakeClient(chain([a])), store, sleep=lambda seconds: None)

        self.assertEqual(first, counts(fetched=1, stored=1))
        self.assertEqual(second, counts(fetched=1, unchanged=1))  # handled again, not a duplicate


class TestRetries(SyncTestCase):
    def test_one_failure_is_retried_after_sleeping_1(self):
        a = order("A1")
        client = FakeClient(chain([a]), failures={None: 1})

        result = self.sync(client)

        self.assertEqual(client.calls, [None, None])
        self.assertEqual(self.sleeps, [1])
        self.assertEqual(self.store.upserts, [("A1", a)])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_two_failures_sleep_1_then_2_and_third_attempt_succeeds(self):
        client = FakeClient(chain([order("A1")]), failures={None: 2})

        result = self.sync(client)

        self.assertEqual(client.calls, [None, None, None])
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(result, counts(fetched=1, stored=1))

    def test_retry_uses_the_same_cursor_on_a_later_page(self):
        client = FakeClient(chain([order("A1")], [order("B1")]), failures={"c1": 1})

        self.sync(client)

        self.assertEqual(client.calls, [None, "c1", "c1"])
        self.assertEqual(self.sleeps, [1])

    def test_attempts_are_counted_per_page(self):
        pages = chain([order("A1")], [order("B1")], [order("C1")])
        client = FakeClient(pages, failures={None: 2, "c1": 2, "c2": 2})

        result = self.sync(client)

        self.assertEqual(client.calls, [None] * 3 + ["c1"] * 3 + ["c2"] * 3)
        self.assertEqual(self.sleeps, [1, 2, 1, 2, 1, 2])
        self.assertEqual(result, counts(fetched=3, stored=3))

    def test_three_failures_raise_sync_failed_with_the_cursor(self):
        client = FakeClient(chain([order("A1")]), failures={None: 3})

        with self.assertRaises(SyncFailed) as caught:
            self.sync(client)

        self.assertIsNone(caught.exception.cursor)
        self.assertEqual(client.calls, [None, None, None])
        self.assertEqual(self.sleeps, [1, 2])  # no sleep after the last attempt
        self.assertIsInstance(caught.exception.__cause__, TransientError)
        self.assertEqual(self.store.calls, [])

    def test_sync_failed_on_a_later_page_keeps_the_earlier_pages(self):
        a = order("A1")
        pages = chain([a], [order("B1")], [order("C1")])
        client = FakeClient(pages, failures={"c1": 5})

        with self.assertRaises(SyncFailed) as caught:
            self.sync(client)

        self.assertEqual(caught.exception.cursor, "c1")
        self.assertEqual(client.calls, [None, "c1", "c1", "c1"])
        self.assertEqual(self.store.batches, [[("A1", a)]])

    def test_other_errors_are_not_retried(self):
        class BrokenClient:
            calls = 0

            def list_orders(self, cursor):
                BrokenClient.calls += 1
                raise ValueError("bad response")

        with self.assertRaises(ValueError):
            self.sync(BrokenClient())

        self.assertEqual(BrokenClient.calls, 1)
        self.assertEqual(self.sleeps, [])

    def test_store_errors_propagate_without_retry(self):
        cases = [("get", order("A1")), ("upsert_many", order("A1")), ("delete", order("A1", status="cancelled"))]
        for failing_method, first in cases:
            with self.subTest(failing_method=failing_method):
                def fail(*args, failing_method=failing_method):
                    raise RuntimeError(f"{failing_method}: disk full")

                store = FakeStore()
                setattr(store, failing_method, fail)
                client = FakeClient(chain([first], [order("B1")]))
                sleeps = []

                with self.assertRaisesRegex(RuntimeError, failing_method):
                    sync_orders(client, store, sleep=sleeps.append)

                self.assertEqual(client.calls, [None])
                self.assertEqual(sleeps, [])


class TestInterface(unittest.TestCase):
    def test_sleep_defaults_to_time_sleep(self):
        default = inspect.signature(sync_orders).parameters["sleep"].default
        self.assertIs(default, time.sleep)

    def test_sync_failed_is_an_exception_with_a_cursor(self):
        error = SyncFailed("c9")
        self.assertIsInstance(error, Exception)
        self.assertEqual(error.cursor, "c9")
        self.assertIn("c9", str(error))

    def test_transient_error_is_an_exception(self):
        self.assertTrue(issubclass(TransientError, Exception))


if __name__ == "__main__":
    unittest.main()
