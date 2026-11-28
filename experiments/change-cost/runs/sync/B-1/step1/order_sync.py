"""Copy orders from a remote orders API into a local store.

Each page is a small impure/pure/impure sandwich: fetch the page (with
retries), decide in a pure step what to store and what to skip, then write.
"""

import time

RETRY_DELAYS = (1, 2)  # seconds slept after the 1st and 2nd failed attempt at a page
MAX_ATTEMPTS = len(RETRY_DELAYS) + 1
SKIPPED_STATUS = "test"


class TransientError(Exception):
    """Raised by the client for temporary failures; the page is retried."""


class SyncFailed(Exception):
    """A page could not be fetched; `cursor` is the cursor that failed."""

    def __init__(self, cursor):
        super().__init__(
            f"gave up fetching orders at cursor {cursor!r} after {MAX_ATTEMPTS} attempts"
        )
        self.cursor = cursor


def sync_orders(client, store, sleep=time.sleep):
    """Fetch every page in order and upsert every order whose status is not "test".

    Pages are written as they arrive, so if SyncFailed is raised, every page
    before its cursor has already been stored.
    """
    counts = {"fetched": 0, "stored": 0, "skipped": 0}
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        to_store, skipped = _split_page(page["orders"])
        for order_id, order in to_store:
            store.upsert(order_id, order)
        counts["fetched"] += len(page["orders"])
        counts["stored"] += len(to_store)
        counts["skipped"] += skipped
        cursor = page["next_cursor"]
        if cursor is None:
            return counts


def _fetch_page(client, cursor, sleep):
    """Return one page, retrying TransientError; raise SyncFailed after the last attempt."""
    for attempt in range(MAX_ATTEMPTS):
        try:
            return client.list_orders(cursor)
        except TransientError as err:
            if attempt == MAX_ATTEMPTS - 1:
                raise SyncFailed(cursor) from err
            sleep(RETRY_DELAYS[attempt])


def _split_page(orders):
    """Return ([(id, order) to upsert], number skipped). Pure: reads, never writes.

    Every id is read before anything is written, so an order without one
    stops the sync before any order from its page is stored.
    """
    to_store = [
        (order["id"], order)
        for order in orders
        if order.get("status") != SKIPPED_STATUS
    ]
    return to_store, len(orders) - len(to_store)
