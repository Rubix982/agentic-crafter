"""Copy orders from a paginated remote orders API into a local store.

The API client and the store are supplied by the caller; this module never
creates them. Each page is applied to the store before the next page is
fetched, so if a sync fails part-way, orders from earlier pages are already
saved (or deleted) and ``SyncFailed.cursor`` identifies the page that could
not be fetched.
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


def _apply_page(store, orders, seen, counts):
    """Apply one page of orders to ``store``, updating ``counts`` in place.

    ``seen`` holds every order id already handled in this sync. An id is
    claimed by its first occurrence whatever its status, so a later copy is
    only counted as a duplicate, even if it differs or the first was a test
    order. That also holds within a page, so no batch repeats an id.

    ``get`` and ``delete`` are called as each order is reached; the orders to
    save are then written with a single ``upsert_many`` call, in page order,
    which is skipped when the page has nothing to save.

    Statuses are matched exactly (``"Cancelled"`` / ``"canceled"`` are ordinary
    statuses and get saved). ``.get`` is used so an order without a status is
    treated like any other saveable order.
    """
    to_save = []
    for order in orders:
        counts["fetched"] += 1
        order_id = order["id"]
        if order_id in seen:
            counts["duplicates"] += 1  # No store calls at all.
            continue
        seen.add(order_id)

        status = order.get("status")
        if status == "test":
            counts["skipped"] += 1  # No store calls at all.
        elif status == "cancelled":
            # Deleted unconditionally, without checking existence first:
            # "deleted" counts cancelled orders received, not rows known to
            # have existed.
            store.delete(order_id)
            counts["deleted"] += 1
        # Plain equality: a stored copy with identical content is unchanged;
        # ``None`` (not yet stored) never equals an order dict.
        elif store.get(order_id) == order:
            counts["unchanged"] += 1
        else:
            to_save.append((order_id, order))

    if to_save:
        store.upsert_many(to_save)
        # Counted only once the batch has been accepted.
        counts["stored"] += len(to_save)


def sync_orders(client, store, sleep=time.sleep):
    """Copy every order from ``client`` into ``store``.

    Pages are requested in order, starting with cursor ``None`` and following
    each page's ``next_cursor`` until it is ``None``.

    Each order id is handled at most once per sync. The first occurrence is
    handled by its exact ``status``; later occurrences (on the same or a later
    page) make no store calls and are counted only in ``fetched`` and
    ``duplicates``:

    * ``"test"``: skipped; the store is not touched.
    * ``"cancelled"``: removed with ``store.delete(order["id"])``; never saved.
    * anything else: ``store.get(order["id"])`` is called first; if it returns
      an order equal to this one nothing is written, otherwise the order is
      saved. A page's orders to save go to one
      ``store.upsert_many([(order_id, order), ...])`` call, in page order,
      made before the next page is fetched; a page with nothing to save makes
      no such call. ``store.upsert`` is never used.

    Returns ``{"fetched": n, "stored": n, "skipped": n, "unchanged": n,
    "deleted": n, "duplicates": n}``. Every fetched order lands in exactly one
    of the other five counts; ``stored`` counts only orders actually passed to
    ``upsert_many``.

    Raises ``SyncFailed`` if a page fails with ``TransientError`` on all
    attempts. Any other exception from the client or the store propagates
    unchanged and is not retried. If ``upsert_many`` fails, that page's
    deletes have already been made but none of its saves are counted, and no
    further page is fetched.
    """
    counts = {
        "fetched": 0,
        "stored": 0,
        "skipped": 0,
        "unchanged": 0,
        "deleted": 0,
        "duplicates": 0,
    }
    seen = set()  # Per call: dedup never carries over between syncs.
    cursor = None
    while True:
        page = _fetch_page(client, cursor, sleep)
        _apply_page(store, page["orders"], seen, counts)
        # Strict indexing: a missing key should fail loudly rather than end
        # the sync early and silently drop the remaining pages.
        cursor = page["next_cursor"]
        if cursor is None:
            return counts
