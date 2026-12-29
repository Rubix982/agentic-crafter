Since `repo` and `mailer` are external collaborators, replace them with mocks. Then assert on the return value, the interactions, call order, and failure behavior.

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
    return {"id": 42, "email": "ada@example.com", "items": ["widget"]}


def test_returns_order_id(repo, mailer, order):
    assert place_order(repo, mailer, order) == 42


def test_saves_order(repo, mailer, order):
    place_order(repo, mailer, order)
    repo.save.assert_called_once_with(order)


def test_sends_confirmation_to_customer(repo, mailer, order):
    place_order(repo, mailer, order)
    mailer.send.assert_called_once_with("ada@example.com", "Thanks for your order")


def test_saves_before_emailing(order):
    # Child mocks share one call log, so ordering is verifiable.
    parent = Mock()
    place_order(parent.repo, parent.mailer, order)
    assert parent.mock_calls == [
        call.repo.save(order),
        call.mailer.send("ada@example.com", "Thanks for your order"),
    ]


def test_save_failure_propagates_and_no_email_sent(repo, mailer, order):
    repo.save.side_effect = RuntimeError("db down")
    with pytest.raises(RuntimeError, match="db down"):
        place_order(repo, mailer, order)
    mailer.send.assert_not_called()


def test_mail_failure_propagates_after_order_saved(repo, mailer, order):
    mailer.send.side_effect = ConnectionError("smtp down")
    with pytest.raises(ConnectionError):
        place_order(repo, mailer, order)
    repo.save.assert_called_once_with(order)  # order persisted, caller sees error


def test_missing_email_raises_after_save(repo, mailer):
    with pytest.raises(KeyError):
        place_order(repo, mailer, {"id": 1})
    repo.save.assert_called_once()  # documents current behavior
```

**Notes:**

- **Use autospec once real classes exist.** If you have concrete classes, use `create_autospec(OrderRepo)` and `create_autospec(Mailer)` instead of bare `Mock()`. A bare mock accepts any method name or signature, so a typo like `repo.sav(...)` would pass silently.
- **The last two tests capture questionable behavior.** They pin what the code does today:
  - A mail outage raises an error even though the order was saved. A caller that retries could then create a duplicate order.
  - An order with no email is persisted first and only fails afterward.

  Consider validating input up front, and sending the email asynchronously (an outbox or queue) or catching mail errors. If you change the behavior, update these tests deliberately; that is the point of having them.
- **The ordering test isn't overkill.** "Save, then notify" is a real business rule. Without that test, someone could swap the two lines and every other test would still pass.