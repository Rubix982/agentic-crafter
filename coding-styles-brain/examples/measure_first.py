"""style.measure-first, toward robust at scale: estimate the cost of every loop whose count comes from outside data,
and measure before and after. Membership tests on a list make this loop quadratic; a set makes it linear."""
import time

# before: looks harmless; `x not in seen` scans the whole list each time
def dedupe_before(items):
    seen, out = [], []
    for x in items:
        if x not in seen:
            seen.append(x); out.append(x)
    return out

# after: same result, constant-time membership
def dedupe_after(items):
    seen, out = set(), []
    for x in items:
        if x not in seen:
            seen.add(x); out.append(x)
    return out

def timed(fn, data):
    t = time.perf_counter(); fn(data); return time.perf_counter() - t

if __name__ == "__main__":
    data = [i % 997 for i in range(5000)]
    assert dedupe_before(data) == dedupe_after(data)
    for n in (2000, 4000):
        d = list(range(n))   # all distinct: the worst case for the list version
        print(f"n={n}: list {timed(dedupe_before, d) * 1e3:.1f} ms, set {timed(dedupe_after, d) * 1e3:.2f} ms")
    print("ok: same result; doubling n roughly quadruples the list version and doubles the set version (timings vary by machine)")
