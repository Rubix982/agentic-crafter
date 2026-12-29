I split this into three parts. A pure function builds the message. A thin adapter is the only code that talks to `smtplib`. `send_welcome_email` takes the mailer as an argument, so the test can pass in a fake that records what was sent, without a network or `unittest.mock`.

```python
# welcome.py
import smtplib
from dataclasses import dataclass
from email.headerregistry import Address
from email.message import EmailMessage
from typing import Protocol


class Mailer(Protocol):
    def send(self, msg: EmailMessage) -> None: ...


@dataclass(frozen=True)
class SmtpMailer:
    host: str
    port: int = 587
    username: str | None = None
    password: str | None = None
    timeout: float = 10.0

    def send(self, msg: EmailMessage) -> None:
        with smtplib.SMTP(self.host, self.port, timeout=self.timeout) as smtp:
            smtp.starttls()
            if self.username:
                smtp.login(self.username, self.password or "")
            smtp.send_message(msg)


def build_welcome_email(name: str, email: str, sender: str) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = Address(display_name=name, addr_spec=email)  # rejects CR/LF
    msg["Subject"] = "Welcome aboard"
    msg.set_content(f"Hi {name},\n\nThanks for signing up.\n")
    return msg


def send_welcome_email(name: str, email: str, mailer: Mailer,
                       sender: str = "no-reply@example.com") -> None:
    mailer.send(build_welcome_email(name, email, sender))
```

```python
# test_welcome.py
import pytest
from welcome import send_welcome_email


class FakeMailer:
    def __init__(self):
        self.sent = []

    def send(self, msg):
        self.sent.append(msg)


def test_sends_one_welcome_email_to_the_new_user():
    mailer = FakeMailer()
    send_welcome_email("Ann", "ann@example.com", mailer, sender="hi@acme.test")
    [msg] = mailer.sent
    assert msg["To"] == "Ann <ann@example.com>"
    assert msg["From"] == "hi@acme.test"
    assert "Hi Ann," in msg.get_content()


def test_rejects_header_injection():
    with pytest.raises(ValueError):
        send_welcome_email("Ann", "ann@example.com\nBcc: all@acme.test", FakeMailer())
```

**Choices:**
- **No mock of `smtplib`:** a mock that asserts `starttls()`/`send_message()` calls breaks on harmless refactors and may not behave like the real library. Check `SmtpMailer` with a few separate integration tests against a local dev SMTP server, kept out of the fast unit tests.
- **Header injection:** user input goes into headers, so this matters. `Address` raises `ValueError` if a value contains CR/LF, which blocks smuggled `Bcc:` lines.
- **Errors:** SMTP failures (`SMTPException`, `OSError`) are raised to the caller. Don't send inside the signup transaction. Put the email on a queue or background job that retries, so a slow mail server can't fail a signup.
- **Assumption:** port 587 with STARTTLS. If your server uses 465, switch to `smtplib.SMTP_SSL`.

**Check by hand:** `Address(display_name="Ann", addr_spec="ann@example.com")` displays as `Ann <ann@example.com>`, so the first test expects exactly that. Add `"\n"` to the address and building the message raises `ValueError` before anything is sent.

Sources: Freeman & Pryce, *Growing Object-Oriented Software* (pp. 54, 69–70); Fowler, "Mocks Aren't Stubs".