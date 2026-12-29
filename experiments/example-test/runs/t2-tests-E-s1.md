I used small fakes that record what happened, not `Mock` objects with `assert_called_once_with`. The tests then check results: what was saved, what was sent and what came back. They keep passing after a harmless refactor, such as passing `order=order` by keyword.

```python
import pytest
from orders import place_order

class FakeRepo:
    def __init__(self, fail=False):
        self.fail, self.saved = fail, []
    def save(self, order):
        if self.fail:
            raise RuntimeError("db down")
        self.saved.append(order)

class FakeMailer:
    def __init__(self, fail=False):
        self.fail, self.sent = fail, []
    def send(self, to, body):
        if self.fail:
            raise ConnectionError("smtp down")
        self.sent.append((to, body))

ORDER = {"id": 42, "email": "ada@example.org"}

def test_saves_order_and_returns_its_id():
    repo = FakeRepo()
    assert place_order(repo, FakeMailer(), ORDER) == 42
    assert repo.saved == [ORDER]

def test_thanks_customer_by_email():
    mailer = FakeMailer()
    place_order(FakeRepo(), mailer, ORDER)
    assert mailer.sent == [("ada@example.org", "Thanks for your order")]

def test_no_email_when_save_fails():
    mailer = FakeMailer()
    with pytest.raises(RuntimeError):
        place_order(FakeRepo(fail=True), mailer, ORDER)
    assert mailer.sent == []

# The next two lock in what the code does now, risky parts included.
def test_mail_failure_raises_after_order_is_saved():
    repo = FakeRepo()
    with pytest.raises(ConnectionError):
        place_order(repo, FakeMailer(fail=True), ORDER)
    assert repo.saved == [ORDER]

def test_missing_email_raises_after_order_is_saved():
    repo = FakeRepo()
    with pytest.raises(KeyError):
        place_order(repo, FakeMailer(), {"id": 7})
    assert repo.saved == [{"id": 7}]
```

**Check it by hand:** swap the two lines in `place_order` so it sends before it saves. In `test_no_email_when_save_fails`, the mail now goes out before `save` raises. So `mailer.sent` is `[("ada@example.org", "Thanks for your order")]`, not `[]`, and the test fails. That test is what checks the save-then-send order.

**Two risks the last two tests lock in.** These are separate changes for you to take or leave. The tests above don't depend on them.

1. **A mail failure looks like a failed order.** The order is already saved, but the caller gets a `ConnectionError`. If the caller retries, the order is saved twice. Possible fixes:
   - catch and log the mail error;
   - queue the email for later;
   - make `save` idempotent on `id`.
2. **The email address is checked only after the save.** An order with no `"email"` is saved, then raises `KeyError`. Read `order["email"]` (or validate the order) before `repo.save`.

If you change either, edit its test on purpose so it states the new behaviour.

Sources: preferring fakes to call-checking mocks comes from Fowler, "Mocks Aren't Stubs". Breaking the code once to see a test fail comes from *The Pragmatic Programmer*, tip 64.