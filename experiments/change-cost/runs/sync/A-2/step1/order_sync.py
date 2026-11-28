"""Copy orders from a remote orders API into a local store."""

import time

MAX_ATTEMPTS = 3
# Seconds to sleep after the 1st and 2nd failed attempts for a page.
RETRY_DELAYS = (1, 2)
SKIPPED_STATUS = "test"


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

    Returns a dict with the number of orders fetched, stored and skipped.
    Raises SyncFailed if a page fails with TransientError on every attempt.
    Any other exception from the client or store propagates unchanged.
    """
    fetched = stored = skipped = 0
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        for order in page["orders"]:
            fetched += 1
            if order.get("status") == SKIPPED_STATUS:
                skipped += 1
                continue
            store.upsert(order["id"], order)
            stored += 1
        cursor = page["next_cursor"]
        if cursor is None:
            break
    return {"fetched": fetched, "stored": stored, "skipped": skipped}
