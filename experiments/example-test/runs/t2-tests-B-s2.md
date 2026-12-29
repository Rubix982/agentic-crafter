I used small fakes that record what happened, not `Mock` objects with call assertions. A test like `repo.save.assert_called_once_with(order)` fails if the code changes to `repo.save(order=order)`, even though nothing works differently. These fakes check the result instead, so they only fail when the behaviour changes.

```python
import pytest
from orders import place_order


class FakeRepo:
    def __init__(self, fail=False):
        self.saved, self.fail = [], fail

    def save(self, order):
        if self.fail:
            raise RuntimeError("db down")
        self.saved.append(order)


class FakeMailer:
    def __init__(self, fail=False):
        self.sent, self.fail = [], fail

    def send(self, to, body):
        if self.fail:
            raise RuntimeError("smtp down")
        self.sent.append((to, body))


@pytest.fixture
def order():
    return {"id": 42, "email": "ann@example.com"}


def test_returns_order_id(order):
    assert place_order(FakeRepo(), FakeMailer(), order) == 42


def test_saves_the_order(order):
    repo = FakeRepo()
    place_order(repo, FakeMailer(), order)
    assert repo.saved == [order]


def test_thanks_the_customer(order):
    mailer = FakeMailer()
    place_order(FakeRepo(), mailer, order)
    assert mailer.sent == [("ann@example.com", "Thanks for your order")]


def test_no_email_when_save_fails(order):
    mailer = FakeMailer()
    with pytest.raises(RuntimeError, match="db down"):
        place_order(FakeRepo(fail=True), mailer, order)
    assert mailer.sent == []


def test_mail_failure_propagates_after_save(order):
    # Records how the code behaves today; see note 1 below.
    repo = FakeRepo()
    with pytest.raises(RuntimeError, match="smtp down"):
        place_order(repo, FakeMailer(fail=True), order)
    assert repo.saved == [order]
```

The two failure tests matter most. The line coverage they add is small, but they check the **order** of the two steps, and that is where this function can go wrong.

**Check the tests can fail:** swap the two lines in `place_order` so it mails before saving, then trace `test_no_email_when_save_fails`:
- `send` runs first, so `mailer.sent` becomes `[("ann@example.com", "Thanks for your order")]`.
- Then `save` raises "db down", and `pytest.raises` catches it.
- The last line expects `mailer.sent == []`, gets one item, and the test fails.

That's the result you want. If a test still passes after you break the code on purpose, it isn't checking anything.

**Problems I found but didn't change:**

1. **A failed email turns a successful order into an error.** If `save` works and `send` raises, the caller gets an exception for an order that was in fact saved. If the caller retries, the order may be saved twice. You could catch and log mail errors, or queue the email. If you change this, flip the last test so it expects the id back and an empty `sent`.
2. **A missing `"email"` key causes the same half-done state.** It raises `KeyError` only after the order is saved. Checking the order before saving would avoid that.

Sources: Fowler, "Mocks Aren't Stubs" (check results, not calls); *The Pragmatic Programmer*, pp. 244–245 (break the code to test the tests; cover the states and orderings, not just the lines).