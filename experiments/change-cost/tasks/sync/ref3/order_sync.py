import time


class TransientError(Exception):
    pass


class SyncFailed(Exception):
    def __init__(self, cursor):
        super().__init__(f"sync failed at cursor {cursor!r}")
        self.cursor = cursor


BACKOFF = (1, 2)


def _fetch(client, cursor, sleep):
    for attempt in range(3):
        try:
            return client.list_orders(cursor)
        except TransientError:
            if attempt == 2:
                raise SyncFailed(cursor)
            sleep(BACKOFF[attempt])


def sync_orders(client, store, sleep=time.sleep):
    summary = {"fetched": 0, "stored": 0, "skipped": 0, "unchanged": 0, "deleted": 0, "duplicates": 0}
    seen = set()
    cursor = None
    while True:
        page = _fetch(client, cursor, sleep)
        batch = []
        for order in page["orders"]:
            summary["fetched"] += 1
            if order["id"] in seen:
                summary["duplicates"] += 1
                continue
            seen.add(order["id"])
            if order["status"] == "test":
                summary["skipped"] += 1
            elif order["status"] == "cancelled":
                store.delete(order["id"])
                summary["deleted"] += 1
            elif store.get(order["id"]) == order:
                summary["unchanged"] += 1
            else:
                batch.append((order["id"], order))
                summary["stored"] += 1
        if batch:
            store.upsert_many(batch)
        cursor = page["next_cursor"]
        if cursor is None:
            return summary
