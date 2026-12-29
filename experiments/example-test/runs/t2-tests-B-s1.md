I used small hand-written fakes instead of `Mock` objects. Each fake keeps a list of what happened, and the tests check those lists. A test written as `mock.send.assert_called_once_with(...)` fails if the code later passes the same values by keyword. These tests fail only when the result changes. (If your real mailer's parameters have other names, rename them in `FakeMailer.send` so keyword calls still work.)

```python
import pytest
from orders import place_order

class FakeRepo:
    def __init__(self, fail=False):
        self.saved, self.fail = [], fail
    def save(self, order):
        if self.fail:
            raise IOError("db down")
        self.saved.append(order)

class FakeMailer:
    def __init__(self, fail=False):
        self.sent, self.fail = [], fail
    def send(self, to, body):
        if self.fail:
            raise ConnectionError("smtp down")
        self.sent.append((to, body))

ORDER = {"id": 42, "email": "a@example.com"}

def test_returns_order_id():
    assert place_order(FakeRepo(), FakeMailer(), ORDER) == 42

def test_saves_order_and_thanks_customer():
    repo, mailer = FakeRepo(), FakeMailer()
    place_order(repo, mailer, ORDER)
    assert repo.saved == [ORDER]
    assert mailer.sent == [("a@example.com", "Thanks for your order")]

def test_no_email_when_save_fails():
    mailer = FakeMailer()
    with pytest.raises(IOError):
        place_order(FakeRepo(fail=True), mailer, ORDER)
    assert mailer.sent == []

# The two tests below record what the code does now, not what it should do.
def test_mail_failure_propagates_after_save():
    repo = FakeRepo()
    with pytest.raises(ConnectionError):
        place_order(repo, FakeMailer(fail=True), ORDER)
    assert repo.saved == [ORDER]

def test_missing_email_raises_after_save():
    repo = FakeRepo()
    with pytest.raises(KeyError):
        place_order(repo, FakeMailer(), {"id": 7})
    assert repo.saved == [{"id": 7}]
```

Most of these tests are about order and failures, because that's where this function can go wrong. The happy path is only one of the cases.

**Two risks the last two tests expose.** These are separate fixes for you to take or leave. If you fix one, update its test on purpose.

1. **The mail fails after the save.** The caller gets an error for an order that was in fact saved, so retrying saves it twice. Fix: catch and log the mail error, or put the email in a queue that is sent after the save.
2. **The email is missing.** The order is saved before anyone notices there's no address. Fix: read `order["email"]` (or check the order) before calling `repo.save`.

**Check that the tests can fail.** Swap the first two lines of `place_order` so it sends before it saves, then trace two tests:
- `test_no_email_when_save_fails`: the send now happens before the save raises. So `mailer.sent == [("a@example.com", "Thanks for your order")]`, not `[]`, and the assert fails.
- `test_missing_email_raises_after_save`: the `KeyError` now happens before the save. So `repo.saved == []`, not `[{"id": 7}]`, and the assert fails.

If either test still passed after the swap, it wouldn't be guarding the order of the calls.

Sources: Fowler, "Mocks Aren't Stubs" (fakes vs. mocks); Feathers, *Working Effectively with Legacy Code*, p. 186 (tests that record current behaviour); *The Pragmatic Programmer*, pp. 244–245 (breaking the code to test the tests; covering states, not lines).