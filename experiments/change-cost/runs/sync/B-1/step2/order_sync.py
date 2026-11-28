"""Copy orders from a remote orders API into a local store.

Each page is handled in three steps: fetch it (with retries), plan in a pure
step what happens to each order (skip, delete or save), then carry out the
plan in page order. Whether a save is needed depends on a read (the stored
copy), so each save is its own small read/compare/write step rather than
part of one batch of reads followed by one batch of writes.
"""

import time

RETRY_DELAYS = (1, 2)  # seconds slept after the 1st and 2nd failed attempt at a page
MAX_ATTEMPTS = len(RETRY_DELAYS) + 1
SKIPPED_STATUS = "test"
DELETED_STATUS = "cancelled"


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
    """Fetch every page in order and bring the store in line with it.

    Orders with status "test" are skipped, orders with status "cancelled" are
    deleted, and every other order is upserted unless the store already holds
    an equal one. Pages are written as they arrive, so if SyncFailed is raised,
    every page before its cursor has already been written.
    """
    counts = {"fetched": 0, "stored": 0, "skipped": 0, "unchanged": 0, "deleted": 0}
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        counts["fetched"] += len(page["orders"])
        for action, order_id, order in _plan_page(page["orders"]):
            counts[_apply(store, action, order_id, order)] += 1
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


def _plan_page(orders):
    """Return [(action, order_id, order)] in page order. Pure: reads, never writes.

    action is "skip", "delete" or "save". Every id is read before anything is
    written, so an order without one stops the sync before any order from its
    page is saved or deleted. Skipped orders need no id.
    """
    plan = []
    for order in orders:
        status = order.get("status")
        if status == SKIPPED_STATUS:
            plan.append(("skip", None, order))
        elif status == DELETED_STATUS:
            plan.append(("delete", order["id"], order))
        else:
            plan.append(("save", order["id"], order))
    return plan


def _apply(store, action, order_id, order):
    """Carry out one planned action on the store; return the count it falls under."""
    if action == "skip":
        return "skipped"
    if action == "delete":
        store.delete(order_id)
        return "deleted"
    # Read right before the write, not once per page up front: an id that
    # appeared earlier in the sync must be compared with what that order wrote.
    if store.get(order_id) == order:
        return "unchanged"
    store.upsert(order_id, order)
    return "stored"
