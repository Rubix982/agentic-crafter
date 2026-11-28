"""Copy orders from a remote orders API into a local store.

Each page is handled in three steps: fetch it (with retries), plan in a pure
step what happens to each order (skip, delete, save, or only count it as a
duplicate of an id already handled in this sync), then carry out the plan:
gets and deletes as each order comes up, then one upsert_many call with the
page's changed orders.

Holding a page's saves back until the end of the page is safe only because
each id is handled at most once per sync: no get in this sync is for an id
that this sync has saved or is about to save, so no get can see a stale copy.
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

    The first occurrence of an order id in this sync is handled by its status:
    "test" orders are skipped, "cancelled" orders are deleted, and every other
    order is saved unless the store already holds an equal one. Later
    occurrences of that id, on the same page or a later one, are only counted
    as duplicates. Pages are written as they arrive, so if SyncFailed is
    raised, every page before its cursor has already been written.
    """
    counts = {
        "fetched": 0,
        "stored": 0,
        "skipped": 0,
        "unchanged": 0,
        "deleted": 0,
        "duplicates": 0,
    }
    seen = set()  # ids already handled in this sync
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        counts["fetched"] += len(page["orders"])
        plan, new_ids = _plan_page(page["orders"], seen)
        seen |= new_ids
        for counted_as in _write_page(store, plan):
            counts[counted_as] += 1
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


def _plan_page(orders, seen):
    """Return (plan, new_ids) for one page. Pure: reads, never writes.

    plan is [(action, order_id, order)] in page order; action is "duplicate",
    "skip", "delete" or "save". An order whose id is in `seen` or came earlier
    on this page is a duplicate, whatever its status. new_ids holds the ids
    this page handles for the first time; `seen` itself is left unchanged.

    Every id is read before anything is written, so an order without one stops
    the sync before any order from its page is saved or deleted. Skipped
    orders need no id, and one without an id is never a duplicate.
    """
    plan = []
    new_ids = set()
    for order in orders:
        status = order.get("status")
        order_id = order.get("id") if status == SKIPPED_STATUS else order["id"]
        if order_id in seen or order_id in new_ids:
            action = "duplicate"
        elif status == SKIPPED_STATUS:
            action = "skip"
        elif status == DELETED_STATUS:
            action = "delete"
        else:
            action = "save"
        if order_id is not None:
            new_ids.add(order_id)
        plan.append((action, order_id, order))
    return plan, new_ids


def _write_page(store, plan):
    """Carry out one page's plan; return the count each order falls under, in page order.

    Gets and deletes are made as each order comes up. Orders that differ from
    their stored copy are collected and saved at the end with one upsert_many
    call, in page order; a page with nothing to save makes no call.
    """
    counted_as = []
    changed = []
    for action, order_id, order in plan:
        if action == "duplicate":
            counted_as.append("duplicates")
        elif action == "skip":
            counted_as.append("skipped")
        elif action == "delete":
            store.delete(order_id)
            counted_as.append("deleted")
        elif store.get(order_id) == order:  # a "save" equal to its stored copy
            counted_as.append("unchanged")
        else:
            changed.append((order_id, order))
            counted_as.append("stored")
    if changed:
        store.upsert_many(changed)
    return counted_as
