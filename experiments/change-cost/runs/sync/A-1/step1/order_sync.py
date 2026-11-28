"""Copy orders from a remote orders API into a local store."""

import time

# Delay (in seconds) passed to ``sleep`` after each failed attempt except the
# last one. One more attempt than there are delays is made per page.
_RETRY_DELAYS = (1, 2)
MAX_ATTEMPTS = len(_RETRY_DELAYS) + 1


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


def sync_orders(client, store, sleep=time.sleep):
    """Copy every order from ``client`` into ``store``.

    Orders with status ``"test"`` are skipped. Returns a dict with the number
    of orders fetched, stored and skipped. Raises SyncFailed if a page still
    fails after all retry attempts; any other exception propagates unchanged.
    """
    fetched = stored = skipped = 0
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        for order in page["orders"]:
            fetched += 1
            if order.get("status") == "test":
                skipped += 1
                continue
            store.upsert(order["id"], order)
            stored += 1
        cursor = page["next_cursor"]
        if cursor is None:
            break
    return {"fetched": fetched, "stored": stored, "skipped": skipped}
