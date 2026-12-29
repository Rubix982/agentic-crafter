"""style.examples-or-properties, toward properties for real invariants: a few chosen examples can pass a buggy function;
a property checked over many generated inputs finds the case nobody thought to write."""
import random

def dedupe_buggy(xs):          # only drops adjacent duplicates
    return [x for i, x in enumerate(xs) if i == 0 or x != xs[i - 1]]

def dedupe_fixed(xs):
    seen, out = set(), []
    for x in xs:
        if x not in seen: seen.add(x); out.append(x)
    return out

def example_tests(f):          # before: hand-picked cases
    return f([]) == [] and f([1, 1, 2]) == [1, 2] and f([3]) == [3]

def property_test(f, trials=300, seed=1):   # after: what must hold for every input
    rng = random.Random(seed)
    for _ in range(trials):
        xs = [rng.randint(0, 5) for _ in range(rng.randint(0, 8))]
        out = f(xs)
        first_seen = list(dict.fromkeys(xs))
        if len(out) != len(set(out)) or out != first_seen:
            return xs                # a counterexample
    return None

if __name__ == "__main__":
    assert example_tests(dedupe_buggy) and example_tests(dedupe_fixed)   # the examples miss the bug
    cx = property_test(dedupe_buggy)
    assert cx is not None and property_test(dedupe_fixed) is None
    print(f"ok: examples pass the buggy version; the property finds {cx}")
