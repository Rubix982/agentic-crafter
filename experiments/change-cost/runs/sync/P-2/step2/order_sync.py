"""Copy orders from a remote orders API into a local store.

The API client and the store are supplied by the caller; this module never
creates them. See SPEC.md for the contract, as amended by CHANGE2.md.
"""

import time

__all__ = ["TransientError", "SyncFailed", "sync_orders"]

# Seconds to wait after each failed attempt that will be retried. The final
# attempt is not followed by a sleep, so there is one more attempt than delays.
RETRY_DELAYS = (1, 2)
MAX_ATTEMPTS = len(RETRY_DELAYS) + 1

# Statuses are matched exactly (case-sensitive, no alternative spellings):
# deleting is destructive, so only the documented value triggers it.
SKIPPED_STATUS = "test"
DELETED_STATUS = "cancelled"


class TransientError(Exception):
    """Raised by the client for temporary failures; the request may be retried."""


class SyncFailed(Exception):
    """A page could not be fetched within the retry budget.

    ``cursor`` is the cursor of the page that failed (``None`` for the first page).
    """

    def __init__(self, cursor):
        super().__init__(
            f"could not fetch orders page at cursor {cursor!r} "
            f"after {MAX_ATTEMPTS} attempts"
        )
        self.cursor = cursor


def _fetch_page(client, cursor, sleep):
    """Fetch one page, retrying TransientError up to MAX_ATTEMPTS times in total."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            return client.list_orders(cursor)
        except TransientError as exc:
            if attempt == MAX_ATTEMPTS:
                raise SyncFailed(cursor) from exc
            sleep(RETRY_DELAYS[attempt - 1])


def _apply(store, order):
    """Apply one order to the store and return the name of the counter to bump.

    Every order lands in exactly one bucket, so the counters always add up to
    the number of orders fetched.
    """
    status = order.get("status")
    if status == SKIPPED_STATUS:
        return "skipped"
    if status == DELETED_STATUS:
        # Deleted unconditionally (no prior get): the spec says to call delete
        # for every cancelled order, so "deleted" counts delete requests, not
        # only orders that happened to be present in the store.
        store.delete(order["id"])
        return "deleted"
    # Plain value equality over the whole order; a missing order (None) is
    # never equal, so it is upserted.
    if store.get(order["id"]) == order:
        return "unchanged"
    store.upsert(order["id"], order)
    return "stored"


def sync_orders(client, store, sleep=time.sleep):
    """Copy every order from ``client`` into ``store``, page by page.

    Each order, as its page arrives, is handled by status (exact match):

    * ``"test"``: skipped; the store is not touched.
    * ``"cancelled"``: ``store.delete(id)`` is called; counted as deleted.
    * anything else: ``store.get(id)`` is called first; if it returns an order
      equal to the new one it is counted as unchanged, otherwise the order is
      passed to ``store.upsert(id, order)`` and counted as stored.

    Returns the counts ``fetched``, ``stored``, ``skipped``, ``unchanged`` and
    ``deleted``; ``fetched`` is always the sum of the other four.

    Raises SyncFailed if a page still fails after all retries. Changes made
    before the failure stay in the store, which is safe because upserts and
    deletes are idempotent. Errors other than TransientError (including any
    raised by the store) are not retried and propagate unchanged.
    """
    counts = {"fetched": 0, "stored": 0, "skipped": 0, "unchanged": 0, "deleted": 0}
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        for order in page["orders"]:
            counts["fetched"] += 1
            counts[_apply(store, order)] += 1
        cursor = page["next_cursor"]
        if cursor is None:
            break
    return counts
