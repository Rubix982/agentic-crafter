"""style.test-the-tests, toward trustworthy: break the code on purpose once and check the test notices.
A test that only checks the type or that nothing raised passes on a broken boundary; one that probes the risky value does not."""

def is_adult(age): return age >= 18
def is_adult_mutant(age): return age > 18      # the off-by-one a careless edit (or a model) might make

def weak_test(f):          # before: runs the code, checks little
    return isinstance(f(30), bool) and f(30) is True and f(5) is False

def strong_test(f):        # after: also probes the boundary, where the risk is
    return weak_test(f) and f(18) is True and f(17) is False

if __name__ == "__main__":
    assert weak_test(is_adult) and weak_test(is_adult_mutant)          # the mutant survives the weak test
    assert strong_test(is_adult) and not strong_test(is_adult_mutant)  # and is caught by the strong one
    print("ok: the weak test passes a broken boundary; the boundary test kills the mutant")
