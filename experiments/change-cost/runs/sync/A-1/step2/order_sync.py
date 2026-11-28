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


def _apply_order(store, order):
    """Apply one order to ``store``; return the name of the counter to bump.

    - status ``"test"``: the store is not touched -> ``"skipped"``
    - status ``"cancelled"``: ``store.delete(id)`` -> ``"deleted"``
      (called whether or not the store currently holds the order)
    - otherwise ``store.get(id)``; if that returns an order equal to this one
      nothing is written -> ``"unchanged"``; else ``store.upsert(id, order)``
      -> ``"stored"``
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
    store.upsert(order_id, order)
    return "stored"


def sync_orders(client, store, sleep=time.sleep):
    """Copy every order from ``client`` into ``store``.

    Returns a dict with the number of orders ``fetched`` and how each one was
    handled: ``stored`` (passed to ``upsert``), ``unchanged`` (the store
    already held an equal order), ``deleted`` (status ``"cancelled"``, passed
    to ``delete``) and ``skipped`` (status ``"test"``). Those four always add
    up to ``fetched``.

    Raises SyncFailed if a page still fails after all retry attempts; any
    other exception (including one from the store) propagates unchanged.
    Store changes made before a failure are not rolled back.
    """
    counts = dict.fromkeys(("fetched", "stored", "skipped", "unchanged", "deleted"), 0)
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        for order in page["orders"]:
            counts["fetched"] += 1
            counts[_apply_order(store, order)] += 1
        cursor = page["next_cursor"]
        if cursor is None:
            break
    return counts
