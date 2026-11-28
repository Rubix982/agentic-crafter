"""Copy orders from a paginated remote orders API into a local store.

The API client and the store are supplied by the caller; this module never
creates them. Pages are applied to the store as they are fetched, so if a sync
fails part-way, orders from earlier pages are already saved (or deleted) and
``SyncFailed.cursor`` identifies the page that could not be fetched.
"""

import time

__all__ = ["TransientError", "SyncFailed", "sync_orders"]

# Seconds to sleep after each failed attempt that will be retried:
# sleep(1) after the first failure, sleep(2) after the second.
_RETRY_DELAYS = (1, 2)
# One initial attempt plus one retry per delay -> 3 attempts per page.
MAX_ATTEMPTS = len(_RETRY_DELAYS) + 1


class TransientError(Exception):
    """Raised by the client for temporary failures that are worth retrying."""


class SyncFailed(Exception):
    """A page could not be fetched within ``MAX_ATTEMPTS`` attempts.

    ``cursor`` is the cursor of the page that failed (``None`` for the first
    page). The last ``TransientError`` is available as ``__cause__``.
    """

    def __init__(self, cursor):
        super().__init__(
            f"failed to fetch orders page at cursor {cursor!r} "
            f"after {MAX_ATTEMPTS} attempts"
        )
        self.cursor = cursor


def _fetch_page(client, cursor, sleep):
    """Fetch one page, retrying ``TransientError`` with the fixed backoff."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            return client.list_orders(cursor)
        except TransientError as exc:
            if attempt == MAX_ATTEMPTS:
                raise SyncFailed(cursor) from exc
        # Only reached after a failed, retryable attempt; never after the last.
        sleep(_RETRY_DELAYS[attempt - 1])
    raise AssertionError("unreachable")  # pragma: no cover


def _apply_order(store, order):
    """Apply one order to ``store`` and return the name of its count bucket.

    Statuses are matched exactly (``"Cancelled"`` / ``"canceled"`` are ordinary
    statuses and get saved). ``.get`` is used so an order without a status is
    treated like any other saveable order.
    """
    status = order.get("status")
    if status == "test":
        return "skipped"  # No store calls at all.
    if status == "cancelled":
        # Deleted unconditionally, without checking existence first: "deleted"
        # counts cancelled orders received, not rows known to have existed.
        store.delete(order["id"])
        return "deleted"
    # Plain equality: a stored copy with identical content is unchanged;
    # ``None`` (not yet stored) never equals an order dict.
    if store.get(order["id"]) == order:
        return "unchanged"
    store.upsert(order["id"], order)
    return "stored"


def sync_orders(client, store, sleep=time.sleep):
    """Copy every order from ``client`` into ``store``.

    Pages are requested in order, starting with cursor ``None`` and following
    each page's ``next_cursor`` until it is ``None``. Each order is handled by
    its exact ``status``:

    * ``"test"``: skipped; the store is not touched.
    * ``"cancelled"``: removed with ``store.delete(order["id"])``; never saved.
    * anything else: ``store.get(order["id"])`` is called first; if it returns
      an order equal to this one nothing is written, otherwise the order is
      saved with ``store.upsert(order["id"], order)``.

    Returns ``{"fetched": n, "stored": n, "skipped": n, "unchanged": n,
    "deleted": n}``. Every fetched order lands in exactly one of the other
    four counts; ``stored`` counts only orders actually passed to ``upsert``.

    Raises ``SyncFailed`` if a page fails with ``TransientError`` on all
    attempts. Any other exception from the client or the store propagates
    unchanged and is not retried.
    """
    counts = {"fetched": 0, "stored": 0, "skipped": 0, "unchanged": 0, "deleted": 0}
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        for order in page["orders"]:
            counts["fetched"] += 1
            # Counted only after the store call succeeds.
            counts[_apply_order(store, order)] += 1
        # Strict indexing: a missing key should fail loudly rather than end
        # the sync early and silently drop the remaining pages.
        cursor = page["next_cursor"]
        if cursor is None:
            return counts
