"""Copy orders from a remote orders API into a local store."""

import time

MAX_ATTEMPTS = 3
# Seconds to sleep after the 1st and 2nd failed attempts for a page.
RETRY_DELAYS = (1, 2)
SKIPPED_STATUS = "test"
DELETED_STATUS = "cancelled"


class TransientError(Exception):
    """Raised by the client for temporary failures."""


class SyncFailed(Exception):
    """Raised when a page could not be fetched after all attempts."""

    def __init__(self, cursor, message=None):
        if message is None:
            message = "failed to fetch page at cursor %r after %d attempts" % (
                cursor,
                MAX_ATTEMPTS,
            )
        super().__init__(message)
        self.cursor = cursor


def _fetch_page(client, cursor, sleep):
    """Fetch one page, retrying TransientError up to MAX_ATTEMPTS times."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            return client.list_orders(cursor)
        except TransientError as exc:
            if attempt == MAX_ATTEMPTS:
                raise SyncFailed(cursor) from exc
            sleep(RETRY_DELAYS[attempt - 1])


def sync_orders(client, store, sleep=time.sleep):
    """Copy every order from ``client`` into ``store``.

    Each order id is processed at most once per call. The first occurrence
    of an id, whatever its status, is handled as below; any later
    occurrence (on the same or a later page) is only counted as a
    duplicate and does not touch the store, even if its contents or status
    differ from the first.

    For the first occurrence of each id:

    - status ``"test"``: skipped; the store is not touched.
    - status ``"cancelled"``: ``store.delete(id)`` is called immediately
      (whether or not the order is currently stored); it is never saved.
    - otherwise: ``store.get(id)`` is called; if it returns an order equal
      (``==``) to the new one nothing is written, else the order is queued
      for saving.

    Once all orders of a page are handled, the queued orders of that page
    are saved with a single ``store.upsert_many(items)`` call, where
    ``items`` is a list of ``(order_id, order)`` tuples in page order. This
    happens before the next page is fetched. No call is made for a page
    with nothing to save. ``store.upsert`` is never called.

    Returns a dict with the number of orders fetched, stored (passed to
    ``upsert_many``), unchanged, deleted, skipped and duplicates;
    ``fetched`` is the sum of the other five.
    Raises SyncFailed if a page fails with TransientError on every attempt;
    pages before it have already been saved.
    Any other exception from the client or store propagates unchanged; the
    queued orders of the page being processed are then not saved.
    """
    fetched = stored = unchanged = deleted = skipped = duplicates = 0
    seen_ids = set()
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        to_save = []
        for order in page["orders"]:
            fetched += 1
            order_id = order["id"]
            if order_id in seen_ids:
                duplicates += 1
                continue
            seen_ids.add(order_id)
            status = order.get("status")
            if status == SKIPPED_STATUS:
                skipped += 1
            elif status == DELETED_STATUS:
                store.delete(order_id)
                deleted += 1
            elif store.get(order_id) == order:
                unchanged += 1
            else:
                to_save.append((order_id, order))
        if to_save:
            store.upsert_many(to_save)
            stored += len(to_save)
        cursor = page["next_cursor"]
        if cursor is None:
            break
    return {
        "fetched": fetched,
        "stored": stored,
        "unchanged": unchanged,
        "deleted": deleted,
        "skipped": skipped,
        "duplicates": duplicates,
    }
