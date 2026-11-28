"""Copy orders from a remote orders API into a local store."""

import time

# Delay (in seconds) passed to ``sleep`` after each failed attempt except the
# last one. One more attempt than there are delays is made per page.
_RETRY_DELAYS = (1, 2)
MAX_ATTEMPTS = len(_RETRY_DELAYS) + 1

# Orders with this status are ignored entirely.
_SKIPPED_STATUS = "test"
# Orders with this status are removed from the store instead of saved.
_DELETED_STATUS = "cancelled"

# Keys of the dict returned by sync_orders.
_COUNTERS = ("fetched", "stored", "skipped", "unchanged", "deleted", "duplicates")

# Returned by _handle_order for an order that must be saved.
_SAVE = "save"


class TransientError(Exception):
    """Raised by the client for temporary failures."""


class SyncFailed(Exception):
    """Raised when a page could not be fetched after all retry attempts.

    ``cursor`` is the cursor of the page that failed (``None`` for the
    first page).
    """

    def __init__(self, cursor, message=None):
        if message is None:
            message = "failed to fetch page with cursor %r after %d attempts" % (
                cursor,
                MAX_ATTEMPTS,
            )
        super().__init__(message)
        self.cursor = cursor


def _fetch_page(client, cursor, sleep):
    """Fetch one page, retrying the same cursor on TransientError."""
    for attempt in range(MAX_ATTEMPTS):
        try:
            return client.list_orders(cursor)
        except TransientError as exc:
            if attempt == MAX_ATTEMPTS - 1:
                raise SyncFailed(cursor) from exc
            sleep(_RETRY_DELAYS[attempt])


def _handle_order(store, order):
    """Handle the first occurrence of an order, except for saving it.

    Returns the name of the counter to bump, or ``_SAVE`` if the caller must
    save the order:

    - status ``"test"``: the store is not touched -> ``"skipped"``
    - status ``"cancelled"``: ``store.delete(id)`` -> ``"deleted"``
      (called whether or not the store currently holds the order)
    - otherwise ``store.get(id)``; if that returns an order equal to this one
      -> ``"unchanged"``; else -> ``_SAVE``
    """
    status = order.get("status")
    if status == _SKIPPED_STATUS:
        return "skipped"
    order_id = order["id"]
    if status == _DELETED_STATUS:
        store.delete(order_id)
        return "deleted"
    if store.get(order_id) == order:  # None (not saved yet) never equals an order
        return "unchanged"
    return _SAVE


def _sync_page(store, orders, seen_ids, counts):
    """Apply one page of orders to ``store`` and update ``counts``.

    An order whose id is already in ``seen_ids`` is only counted as a
    duplicate. The orders to save are passed, in page order, to a single
    ``store.upsert_many`` call after the whole page has been handled; there
    is no call if nothing needs saving.
    """
    to_save = []
    for order in orders:
        counts["fetched"] += 1
        order_id = order["id"]
        if order_id in seen_ids:
            counts["duplicates"] += 1
            continue
        seen_ids.add(order_id)
        outcome = _handle_order(store, order)
        if outcome == _SAVE:
            to_save.append((order_id, order))
        else:
            counts[outcome] += 1
    if to_save:
        store.upsert_many(to_save)
        counts["stored"] += len(to_save)


def sync_orders(client, store, sleep=time.sleep):
    """Copy every order from ``client`` into ``store``.

    Each order id is handled at most once per call: its first occurrence
    (on any page, including the same page) is handled as described below,
    and any later occurrence is only counted as a duplicate, whatever its
    contents.

    Returns a dict with the number of orders ``fetched`` and how each one was
    handled: ``stored`` (passed to ``upsert_many``), ``unchanged`` (the store
    already held an equal order), ``deleted`` (status ``"cancelled"``, passed
    to ``delete``), ``skipped`` (status ``"test"``) and ``duplicates`` (id
    already seen during this sync). Those five always add up to ``fetched``.

    Each page's orders are saved with one ``upsert_many`` call before the next
    page is fetched.

    Raises SyncFailed if a page still fails after all retry attempts; any
    other exception (including one from the store) propagates unchanged.
    Store changes made before a failure are not rolled back. If a store call
    fails part-way through a page, that page's saves are not made (its
    deletes made before the failure stay).
    """
    counts = dict.fromkeys(_COUNTERS, 0)
    seen_ids = set()
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        _sync_page(store, page["orders"], seen_ids, counts)
        cursor = page["next_cursor"]
        if cursor is None:
            break
    return counts
