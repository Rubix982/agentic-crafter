"""style.modularity-glue, toward functional (Hughes): separate the generator of candidates from the rule that picks one,
so either can change or be reused alone."""
import math

# before: Newton's square root, with the stopping rule wired into the loop
def sqrt_before(n, eps=1e-10):
    x = n / 2 or 1.0
    while True:
        nxt = (x + n / x) / 2
        if abs(nxt - x) < eps: return nxt
        x = nxt

# after: an endless generator of approximations, and a separate selector
def approximations(n):
    x = n / 2 or 1.0
    while True:
        yield x
        x = (x + n / x) / 2

def within(eps, seq):
    prev = next(seq)
    for x in seq:
        if abs(x - prev) < eps: return x
        prev = x

def relative(eps, seq):   # a different stopping rule, reused with the same generator
    prev = next(seq)
    for x in seq:
        if abs(x - prev) < eps * abs(x): return x
        prev = x

if __name__ == "__main__":
    for n in (2.0, 10.0, 12345.0):
        assert math.isclose(sqrt_before(n), within(1e-10, approximations(n)))
        assert math.isclose(relative(1e-12, approximations(n)), math.sqrt(n))
    print("ok: same roots; a second stopping rule needed no change to the generator")
