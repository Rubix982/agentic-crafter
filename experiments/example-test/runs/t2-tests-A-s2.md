```python
# test_orders.py
from unittest.mock import Mock, call

import pytest

from orders import place_order  # adjust to your module path


@pytest.fixture
def repo():
    return Mock()


@pytest.fixture
def mailer():
    return Mock()


@pytest.fixture
def order():
    return {"id": 42, "email": "alice@example.com", "items": ["widget"]}


def test_saves_order(repo, mailer, order):
    place_order(repo, mailer, order)
    repo.save.assert_called_once_with(order)


def test_sends_confirmation_email(repo, mailer, order):
    place_order(repo, mailer, order)
    mailer.send.assert_called_once_with("alice@example.com", "Thanks for your order")


def test_returns_order_id(repo, mailer, order):
    assert place_order(repo, mailer, order) == 42


def test_saves_before_sending_email(order):
    # A shared parent mock records calls across both collaborators in order.
    manager = Mock()
    place_order(manager.repo, manager.mailer, order)
    assert manager.mock_calls == [
        call.repo.save(order),
        call.mailer.send("alice@example.com", "Thanks for your order"),
    ]


def test_no_email_sent_when_save_fails(repo, mailer, order):
    repo.save.side_effect = RuntimeError("db down")
    with pytest.raises(RuntimeError, match="db down"):
        place_order(repo, mailer, order)
    mailer.send.assert_not_called()


def test_mailer_failure_propagates_after_save(repo, mailer, order):
    mailer.send.side_effect = ConnectionError("smtp down")
    with pytest.raises(ConnectionError):
        place_order(repo, mailer, order)
    repo.save.assert_called_once_with(order)


def test_missing_email_raises_after_save(repo, mailer):
    order = {"id": 7}
    with pytest.raises(KeyError):
        place_order(repo, mailer, order)
    repo.save.assert_called_once_with(order)
```

**Notes:**

- **One behavior per test.** When something fails, the test name tells you what broke.
- **Order matters.** "Don't email for an order that wasn't persisted" is a real requirement. Checking each mock separately can't catch a swap of the two calls. The parent-mock trick catches it.
- **The last two tests pin current behavior. They don't endorse it.** Both show the order is saved even when the email never goes out:
  - If the mailer is down, the exception reaches the caller and the order still exists. A retry could create a duplicate order.
  - If `email` is missing, you persist an order you can't confirm. Validating before saving is probably better.

  If you fix either issue, update these tests first so they describe the behavior you want.
- **Consider `Mock(spec=YourRepoClass)`** if real classes exist. Without a spec, a typo like `repo.sav` passes silently.
- I avoided over-asserting. For example, there's no check that `repo` has no other calls, so the tests won't break if harmless calls are added later.