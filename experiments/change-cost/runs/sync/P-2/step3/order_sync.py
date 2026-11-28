"""Copy orders from a remote orders API into a local store.

The API client and the store are supplied by the caller; this module never
creates them. See SPEC.md for the contract, as amended by CHANGE2.md and
CHANGE3.md.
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


def _classify(store, order):
    """Handle the first occurrence of an order and return its counter name.

    Skipped and cancelled orders are dealt with here (cancelled ones are
    deleted immediately). ``"stored"`` means the order differs from the saved
    copy and must go into the page's ``upsert_many`` batch; the caller does
    the saving.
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
    # never equal, so it is saved.
    if store.get(order["id"]) == order:
        return "unchanged"
    return "stored"


def sync_orders(client, store, sleep=time.sleep):
    """Copy every order from ``client`` into ``store``, page by page.

    Each order id is processed at most once per sync. Any later occurrence of
    an id already seen in this sync, on the same page or a later one, is
    counted in ``fetched`` and ``duplicates`` and otherwise ignored, even if its
    contents or status differ. The first occurrence is handled by status
    (exact match):

    * ``"test"``: skipped; the store is not touched.
    * ``"cancelled"``: ``store.delete(id)`` is called; counted as deleted.
    * anything else: ``store.get(id)`` is called first; if it returns an order
      equal to the new one it is counted as unchanged, otherwise it is saved
      and counted as stored.

    Orders to save are collected per page and passed, in page order, to one
    ``store.upsert_many([(id, order), ...])`` call. The call is made after the
    page has been processed and before the next page is fetched. A page with
    nothing to save makes no call. Since an id is processed only once, no id
    is both deleted and saved in one sync. Deleting immediately while saving
    at the end of the page therefore cannot reorder writes to the same id.

    Returns the counts ``fetched``, ``stored``, ``skipped``, ``unchanged``,
    ``deleted`` and ``duplicates``. ``fetched`` is always the sum of the
    other five.

    Raises SyncFailed if a page still fails after all retries. Changes from
    earlier pages stay in the store, which is safe because upserts and deletes
    are idempotent. Errors other than TransientError (including any raised by
    the store) are not retried and propagate unchanged.
    """
    counts = {
        "fetched": 0,
        "stored": 0,
        "skipped": 0,
        "unchanged": 0,
        "deleted": 0,
        "duplicates": 0,
    }
    # Local to this call, so every sync starts with nothing seen.
    seen_ids = set()
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        to_save = []
        for order in page["orders"]:
            counts["fetched"] += 1
            order_id = order["id"]
            if order_id in seen_ids:
                counts["duplicates"] += 1
                continue
            seen_ids.add(order_id)
            outcome = _classify(store, order)
            if outcome == "stored":
                to_save.append((order_id, order))
            else:
                counts[outcome] += 1
        if to_save:
            store.upsert_many(to_save)
            # Counted only once the batch is handed over: "stored" is the
            # number of orders actually passed to upsert_many.
            counts["stored"] += len(to_save)
        cursor = page["next_cursor"]
        if cursor is None:
            break
    return counts
