"""style.mocks-or-real, toward classical: test what the code did with a small fake, not which calls it made.
A refactor that keeps behaviour (here, passing the same argument by keyword) breaks the call-asserting mock test
and leaves the fake-based test passing. This is the brittleness E-070 measured: 40 of 53 plain-Claude tests broke this way."""
from unittest.mock import Mock

def place_order_v1(repo, order): repo.save(order)
def place_order_v2(repo, order): repo.save(order=order)    # same behaviour after a harmless refactor

class FakeRepo:
    def __init__(self): self.saved = []
    def save(self, order): self.saved.append(order)

def mock_test(place_order):           # before: asserts the exact call
    repo = Mock(); place_order(repo, {"id": 1})
    repo.save.assert_called_once_with({"id": 1})

def fake_test(place_order):           # after: asserts the outcome
    repo = FakeRepo(); place_order(repo, {"id": 1})
    assert repo.saved == [{"id": 1}]

def passes(test, impl):
    try: test(impl); return True
    except AssertionError: return False

if __name__ == "__main__":
    assert passes(mock_test, place_order_v1) and not passes(mock_test, place_order_v2)
    assert passes(fake_test, place_order_v1) and passes(fake_test, place_order_v2)
    print("ok: the mock test fails on a behaviour-preserving refactor; the fake test does not")
