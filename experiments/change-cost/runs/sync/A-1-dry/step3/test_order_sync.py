import unittest
from unittest import mock
import order_sync


def page(orders, nxt=None):
    return {"orders": orders, "next_cursor": nxt}


class T(unittest.TestCase):
    def test_pages_and_skip(self):
        client = mock.Mock(); client.list_orders.side_effect = [page([{"id": "1", "status": "paid"}], "c2"), page([{"id": "2", "status": "test"}])]
        store = mock.Mock(); store.get.return_value = None
        r = order_sync.sync_orders(client, store, sleep=mock.Mock())
        self.assertEqual(r, {"fetched": 2, "stored": 1, "skipped": 1, "unchanged": 0, "deleted": 0, "duplicates": 0})
        store.upsert_many.assert_called_once_with([("1", {"id": "1", "status": "paid"})])
        self.assertEqual(client.list_orders.call_args_list, [mock.call(None), mock.call("c2")])

    def test_retry_backoff(self):
        client = mock.Mock(); client.list_orders.side_effect = [order_sync.TransientError(), order_sync.TransientError(), page([])]
        sleep = mock.Mock()
        order_sync.sync_orders(client, mock.Mock(), sleep=sleep)
        self.assertEqual(sleep.call_args_list, [mock.call(1), mock.call(2)])

    def test_gives_up(self):
        client = mock.Mock(); client.list_orders.side_effect = order_sync.TransientError()
        with self.assertRaises(order_sync.SyncFailed) as cm:
            order_sync.sync_orders(client, mock.Mock(), sleep=mock.Mock())
        self.assertIsNone(cm.exception.cursor); self.assertEqual(client.list_orders.call_count, 3)

    def test_unchanged_and_cancelled(self):
        client = mock.Mock(); client.list_orders.return_value = page([{"id": "1", "status": "paid"}, {"id": "2", "status": "cancelled"}])
        store = mock.Mock(); store.get.return_value = {"id": "1", "status": "paid"}
        r = order_sync.sync_orders(client, store, sleep=mock.Mock())
        self.assertEqual((r["unchanged"], r["deleted"]), (1, 1)); store.upsert_many.assert_not_called(); store.delete.assert_called_once_with("2")

    def test_duplicates(self):
        client = mock.Mock(); client.list_orders.side_effect = [page([{"id": "1", "status": "paid"}], "c2"), page([{"id": "1", "status": "paid"}])]
        store = mock.Mock(); store.get.return_value = None
        r = order_sync.sync_orders(client, store, sleep=mock.Mock())
        self.assertEqual((r["fetched"], r["duplicates"], r["stored"]), (2, 1, 1))
