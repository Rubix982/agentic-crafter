I've assumed STARTTLS on port 587 with optional auth. Adjust `SmtpConfig` defaults to match your server.

```python
# welcome.py
import smtplib
from dataclasses import dataclass
from email.message import EmailMessage


@dataclass(frozen=True)
class SmtpConfig:
    host: str
    port: int = 587
    username: str | None = None
    password: str | None = None
    sender: str = "no-reply@example.com"
    timeout: float = 10.0


def send_welcome_email(cfg: SmtpConfig, to_addr: str, name: str) -> None:
    msg = EmailMessage()  # rejects CR/LF in headers, blocking header injection
    msg["From"] = cfg.sender
    msg["To"] = to_addr
    msg["Subject"] = "Welcome aboard!"
    msg.set_content(
        f"Hi {name},\n\n"
        "Thanks for signing up. We're glad to have you.\n\n"
        "- The Team"
    )

    with smtplib.SMTP(cfg.host, cfg.port, timeout=cfg.timeout) as smtp:
        smtp.starttls()
        if cfg.username:
            smtp.login(cfg.username, cfg.password)
        smtp.send_message(msg)
```

```python
# test_welcome.py
from unittest.mock import MagicMock

import pytest

import welcome
from welcome import SmtpConfig, send_welcome_email


@pytest.fixture
def smtp(monkeypatch):
    smtp_cls = MagicMock()
    monkeypatch.setattr(welcome.smtplib, "SMTP", smtp_cls)
    return smtp_cls


def test_sends_welcome_email(smtp):
    cfg = SmtpConfig(host="smtp.test", port=2525,
                     username="u", password="p", sender="hi@test")

    send_welcome_email(cfg, "ada@example.com", "Ada")

    smtp.assert_called_once_with("smtp.test", 2525, timeout=10.0)
    server = smtp.return_value.__enter__.return_value
    server.starttls.assert_called_once()
    server.login.assert_called_once_with("u", "p")

    msg = server.send_message.call_args.args[0]
    assert msg["To"] == "ada@example.com"
    assert msg["From"] == "hi@test"
    assert msg["Subject"] == "Welcome aboard!"
    assert "Hi Ada" in msg.get_content()


def test_skips_login_without_credentials(smtp):
    send_welcome_email(SmtpConfig(host="smtp.test"), "ada@example.com", "Ada")

    server = smtp.return_value.__enter__.return_value
    server.login.assert_not_called()
    server.send_message.assert_called_once()
```

**Design notes:**
- **Config is passed in** rather than read from globals or env inside the function. Load it once at startup from env or your secrets manager. This also keeps tests free of environment setup.
- **The timeout is explicit.** `smtplib`'s default can block indefinitely on a hung server.
- **The context manager** guarantees `QUIT` and socket cleanup even if `send_message` raises.
- **Mocking `smtplib.SMTP`** keeps the test fast and hermetic. The test asserts on the actual `EmailMessage` sent, not just that "something was called". For integration coverage, add a separate test against `aiosmtpd` or MailHog.
- **In production,** don't send inline in the signup request path. Enqueue it (Celery, RQ, SQS) with retries so SMTP hiccups don't fail registrations. Consider an HTML alternative via `msg.add_alternative(...)` and a templating engine once the copy grows.