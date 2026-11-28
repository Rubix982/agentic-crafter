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


def sync_orders(client, store, sleep=time.sleep):
    """Fetch every page of orders, in order, and save each non-test order.

    Each page is saved before the next is fetched, so if SyncFailed is raised the
    earlier pages are already stored and the sync can resume from its `cursor`.
    Returns the number of orders fetched, stored and skipped.
    """
    counts = {"fetched": 0, "stored": 0, "skipped": 0}
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        for order in page["orders"]:
            counts["fetched"] += 1
            if order.get("status") == _SKIPPED_STATUS:
                counts["skipped"] += 1
            else:
                store.upsert(order["id"], order)
                counts["stored"] += 1
        cursor = page["next_cursor"]
        if cursor is None:
            return counts


def _fetch_page(client, cursor, sleep):
    """Fetch one page, retrying TransientError; raise SyncFailed when every attempt fails."""
    for attempt in range(1, _ATTEMPTS_PER_PAGE + 1):
        try:
            return client.list_orders(cursor)
        except TransientError as error:
            if attempt == _ATTEMPTS_PER_PAGE:
                raise SyncFailed(cursor) from error
            sleep(attempt)  # 1 s after the first failed attempt, 2 s after the second
