"""Copy orders from a remote orders API into a local store.

The API client and the store are supplied by the caller; this module never
creates them. See SPEC.md for the contract.
"""

import time

__all__ = ["TransientError", "SyncFailed", "sync_orders"]

# Seconds to wait after each failed attempt that will be retried. The final
# attempt is not followed by a sleep, so there is one more attempt than delays.
RETRY_DELAYS = (1, 2)
MAX_ATTEMPTS = len(RETRY_DELAYS) + 1

SKIPPED_STATUS = "test"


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


def sync_orders(client, store, sleep=time.sleep):
    """Copy every order from ``client`` into ``store``, page by page.

    Orders whose status is exactly ``"test"`` are skipped; all others are
    upserted under their ``id`` as each page arrives. Returns the number of
    orders fetched, stored and skipped.

    Raises SyncFailed if a page still fails after all retries. Pages processed
    before the failure stay stored, which is safe because upserts are
    idempotent. Errors other than TransientError are not retried and propagate
    unchanged.
    """
    fetched = stored = skipped = 0
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        for order in page["orders"]:
            fetched += 1
            if order.get("status") == SKIPPED_STATUS:
                skipped += 1
            else:
                store.upsert(order["id"], order)
                stored += 1
        cursor = page["next_cursor"]
        if cursor is None:
            break
    return {"fetched": fetched, "stored": stored, "skipped": skipped}
