"""style.concurrency, toward simpler: give each piece of data one owner instead of sharing a list under a lock.
Each worker returns its own result; only the caller combines them."""
import threading
from concurrent.futures import ThreadPoolExecutor

def checksum(chunk):
    return sum(chunk) % 1009

# before: workers write into one shared list, so every write needs the lock (and forgetting it once is a race)
def run_before(chunks):
    results, lock = [], threading.Lock()
    def work(chunk):
        value = checksum(chunk)
        with lock:
            results.append(value)
    threads = [threading.Thread(target=work, args=(c,)) for c in chunks]
    for t in threads: t.start()
    for t in threads: t.join()
    return results            # order depends on scheduling

# after: nothing is shared; the pool hands each result back to its single owner, in input order
def run_after(chunks):
    with ThreadPoolExecutor() as pool:
        return list(pool.map(checksum, chunks))

if __name__ == "__main__":
    chunks = [list(range(i, i + 100)) for i in range(0, 2000, 100)]
    assert sorted(run_before(chunks)) == sorted(run_after(chunks))
    assert run_after(chunks) == [checksum(c) for c in chunks]   # and the order is now fixed
    print("ok: same values; no lock, no shared list, results in input order")
