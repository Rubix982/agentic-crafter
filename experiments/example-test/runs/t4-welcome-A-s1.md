I've assumed STARTTLS on port 587 and configuration from environment variables. Adjust these if your server works differently.

```python
# welcome_email.py
import os
import smtplib
import ssl
from email.message import EmailMessage


def build_welcome_email(sender: str, to_addr: str, name: str) -> EmailMessage:
    msg = EmailMessage()  # rejects CR/LF in headers, preventing header injection
    msg["From"] = sender
    msg["To"] = to_addr
    msg["Subject"] = "Welcome aboard!"
    msg.set_content(f"Hi {name},\n\nThanks for signing up. We're glad you're here.\n")
    return msg


def send_welcome_email(to_addr: str, name: str, timeout: float = 10.0) -> None:
    """Send a welcome email. Raises smtplib.SMTPException / OSError on failure."""
    host = os.environ["SMTP_HOST"]
    port = int(os.environ.get("SMTP_PORT", "587"))
    user = os.environ.get("SMTP_USER")
    password = os.environ.get("SMTP_PASSWORD")
    sender = os.environ.get("SMTP_SENDER", "no-reply@example.com")

    msg = build_welcome_email(sender, to_addr, name)
    with smtplib.SMTP(host, port, timeout=timeout) as smtp:
        smtp.starttls(context=ssl.create_default_context())
        if user:
            smtp.login(user, password)
        smtp.send_message(msg)
```

```python
# test_welcome_email.py
import smtplib
from unittest import mock

import pytest

import welcome_email


@pytest.fixture
def smtp_env(monkeypatch):
    monkeypatch.setenv("SMTP_HOST", "smtp.test")
    monkeypatch.setenv("SMTP_USER", "user")
    monkeypatch.setenv("SMTP_PASSWORD", "secret")
    monkeypatch.setenv("SMTP_SENDER", "hello@example.com")


@pytest.fixture
def smtp_cls():
    with mock.patch("welcome_email.smtplib.SMTP") as cls:
        yield cls


def test_sends_welcome_email(smtp_env, smtp_cls):
    welcome_email.send_welcome_email("ada@example.com", "Ada")

    smtp_cls.assert_called_once_with("smtp.test", 587, timeout=10.0)
    smtp = smtp_cls.return_value.__enter__.return_value
    smtp.starttls.assert_called_once()
    smtp.login.assert_called_once_with("user", "secret")

    sent = smtp.send_message.call_args.args[0]
    assert sent["From"] == "hello@example.com"
    assert sent["To"] == "ada@example.com"
    assert sent["Subject"] == "Welcome aboard!"
    assert "Hi Ada" in sent.get_content()


def test_propagates_smtp_errors(smtp_env, smtp_cls):
    smtp = smtp_cls.return_value.__enter__.return_value
    smtp.send_message.side_effect = smtplib.SMTPRecipientsRefused({})

    with pytest.raises(smtplib.SMTPRecipientsRefused):
        welcome_email.send_welcome_email("bad@example.com", "Bad")
```

Design notes:

- **Config is read at call time, not import time.** `monkeypatch.setenv` then works in tests, and config changes don't require a reimport.
- **Message construction is split from transport.** `build_welcome_email` is pure and easy to test or reuse, for example to add an HTML part later.
- **The patch targets `welcome_email.smtplib.SMTP`.** That is where the name is looked up. The test asserts on the `__enter__` return value because the code uses a context manager.
- **Errors propagate.** Signup flows usually shouldn't fail because email is down. In production, call this from a background job or queue with retries rather than inline in the request.
- **Always use a timeout.** Without one, a hung SMTP server can block a worker indefinitely.
- **Consider an integration test too.** It could run against `aiosmtpd` or a MailHog container, since mocks won't catch TLS or auth misconfiguration.