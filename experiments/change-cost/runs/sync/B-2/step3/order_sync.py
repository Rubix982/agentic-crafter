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

    Each order id is handled at most once per sync; later occurrences, on any page,
    are only counted as duplicates. Of the first occurrences, test orders are skipped,
    cancelled orders are deleted, and every other order is saved unless the store
    already holds an equal one. A page's orders to save go to the store in one
    upsert_many call, in page order, after that page's gets and deletes; since no id
    is handled twice, no get can depend on a save still waiting in the batch.
    Each page is applied before the next is fetched, so if SyncFailed is raised the
    earlier pages are already in the store and the sync can resume from its `cursor`.
    Returns the number of orders fetched, and how many were stored, skipped,
    unchanged, deleted and duplicates; those five add up to the number fetched.
    """
    counts = {"fetched": 0, "stored": 0, "skipped": 0, "unchanged": 0, "deleted": 0, "duplicates": 0}
    seen_ids = set()
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        to_save = []
        for order in page["orders"]:
            counts["fetched"] += 1
            if order["id"] in seen_ids:
                counts["duplicates"] += 1
                continue
            seen_ids.add(order["id"])
            outcome = _handle_order(store, order)
            counts[outcome] += 1
            if outcome == "stored":
                to_save.append((order["id"], order))
        if to_save:
            store.upsert_many(to_save)
        cursor = page["next_cursor"]
        if cursor is None:
            return counts


def _handle_order(store, order):
    """Skip, delete or compare one order; return the name of the count it belongs to.

    An order returned as "stored" is not saved here: the caller saves all of a page's
    stored orders with one upsert_many call.
    """
    status = order.get("status")
    if status == _SKIPPED_STATUS:
        return "skipped"
    if status == _DELETED_STATUS:
        store.delete(order["id"])
        return "deleted"
    if store.get(order["id"]) == order:
        return "unchanged"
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
