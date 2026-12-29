I used small fakes that record what happened rather than `Mock` objects with `assert_called_once_with`. These tests check results: what was saved, what was sent, and in what order. Tests that check exact calls break when someone makes a harmless change, such as passing the same values by keyword.

```python
import pytest
from orders import place_order


class FakeRepo:
    def __init__(self, log):
        self.log, self.saved, self.fail = log, [], None

    def save(self, order):
        if self.fail:
            raise self.fail
        self.saved.append(order)
        self.log.append("save")


class FakeMailer:
    def __init__(self, log):
        self.log, self.sent, self.fail = log, [], None

    def send(self, to, body):
        if self.fail:
            raise self.fail
        self.sent.append((to, body))
        self.log.append("send")


@pytest.fixture
def log():
    return []

@pytest.fixture
def repo(log):
    return FakeRepo(log)

@pytest.fixture
def mailer(log):
    return FakeMailer(log)

@pytest.fixture
def order():
    return {"id": 42, "email": "ada@example.org"}


def test_returns_order_id(repo, mailer, order):
    assert place_order(repo, mailer, order) == 42

def test_saves_the_order(repo, mailer, order):
    place_order(repo, mailer, order)
    assert repo.saved == [order]

def test_thanks_the_customer(repo, mailer, order):
    place_order(repo, mailer, order)
    assert mailer.sent == [("ada@example.org", "Thanks for your order")]

def test_saves_before_emailing(repo, mailer, order, log):
    place_order(repo, mailer, order)
    assert log == ["save", "send"]

def test_no_email_when_save_fails(repo, mailer, order):
    repo.fail = IOError("db down")
    with pytest.raises(IOError):
        place_order(repo, mailer, order)
    assert mailer.sent == []

def test_mail_failure_propagates_after_save(repo, mailer, order):
    mailer.fail = ConnectionError("smtp down")
    with pytest.raises(ConnectionError):
        place_order(repo, mailer, order)
    assert repo.saved == [order]
```

The fakes' parameter names (`to`, `body`) should match your real mailer's, so keyword calls still work.

**How to check the tests can fail:** swap the first two lines of `place_order` so it emails before saving.
- `test_saves_before_emailing` then fails, because the log becomes `["send", "save"]`.
- `test_no_email_when_save_fails` also fails, because the thank-you email has already gone out when `save` raises.

If both still pass after the swap, the tests aren't checking the order of the steps.

**Risks in the function itself.** These are separate from the tests, so take or leave them:

1. **Missing `"email"` key.** `order["email"]` raises a `KeyError` *after* the order is saved. The order is stored, no email goes out, and the caller sees an error. Fix: read `email` and `id` before calling `save`, or check the order once where it enters the system.
2. **Mailer failure after a successful save.** The caller gets an exception for an order that was actually placed, and a retry would save it twice. You might prefer to log or queue failed emails instead of raising. `test_mail_failure_propagates_after_save` locks in the current behaviour; change that test if you change the policy.

Sources: Fowler, "Mocks Aren't Stubs" (checking results vs. checking calls); *The Pragmatic Programmer*, pp. 244–245 (break the code on purpose to test the tests).