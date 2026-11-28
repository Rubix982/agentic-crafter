"""Copy orders from a remote orders API into a local store."""

import time


class TransientError(Exception):
    """Raised by the client for a temporary failure; the same request may succeed if retried."""


class SyncFailed(Exception):
    """A page could not be fetched in any attempt; `cursor` is the cursor of that page."""

    def __init__(self, cursor):
        super().__init__(f"could not fetch the orders page at cursor {cursor!r}")
        self.cursor = cursor


_ATTEMPTS_PER_PAGE = 3
_SKIPPED_STATUS = "test"
_DELETED_STATUS = "cancelled"


def sync_orders(client, store, sleep=time.sleep):
    """Fetch every page of orders, in order, and apply each order to the store.

    Test orders are skipped, cancelled orders are deleted, and every other order is
    saved unless the store already holds an equal one. Each page is applied before
    the next is fetched, so if SyncFailed is raised the earlier pages are already in
    the store and the sync can resume from its `cursor`.
    Returns the number of orders fetched, and how many were stored, skipped,
    unchanged and deleted; those four add up to the number fetched.
    """
    counts = {"fetched": 0, "stored": 0, "skipped": 0, "unchanged": 0, "deleted": 0}
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        for order in page["orders"]:
            counts["fetched"] += 1
            counts[_apply_order(store, order)] += 1
        cursor = page["next_cursor"]
        if cursor is None:
            return counts


def _apply_order(store, order):
    """Skip, delete or save one order; return the name of the count it belongs to."""
    status = order.get("status")
    if status == _SKIPPED_STATUS:
        return "skipped"
    if status == _DELETED_STATUS:
        store.delete(order["id"])
        return "deleted"
    if store.get(order["id"]) == order:
        return "unchanged"
    store.upsert(order["id"], order)
    return "stored"


def _fetch_page(client, cursor, sleep):
    """Fetch one page, retrying TransientError; raise SyncFailed when every attempt fails."""
    for attempt in range(1, _ATTEMPTS_PER_PAGE + 1):
        try:
            return client.list_orders(cursor)
        except TransientError as error:
            if attempt == _ATTEMPTS_PER_PAGE:
                raise SyncFailed(cursor) from error
            sleep(attempt)  # 1 s after the first failed attempt, 2 s after the second
