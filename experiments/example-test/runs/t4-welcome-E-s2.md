Build the message in a pure function, keep `smtplib` inside one small class, and pass that class in. The test can then hand in a fake mailer and check the email that would go out.

```python
# welcome.py
import smtplib, ssl
from dataclasses import dataclass
from email.message import EmailMessage

@dataclass(frozen=True)
class User:
    name: str
    email: str

def build_welcome_email(user: User, sender: str) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = user.email
    msg["Subject"] = "Welcome aboard!"
    msg.set_content(f"Hi {user.name},\n\nThanks for signing up.\n")
    return msg

class SmtpMailer:
    """The only code that knows about smtplib."""
    def __init__(self, host, port=587, username=None, password=None, timeout=10):
        self.host, self.port, self.timeout = host, port, timeout
        self.username, self.password = username, password

    def send(self, msg: EmailMessage) -> None:
        with smtplib.SMTP(self.host, self.port, timeout=self.timeout) as smtp:
            smtp.starttls(context=ssl.create_default_context())
            if self.username:
                smtp.login(self.username, self.password)
            smtp.send_message(msg)

def send_welcome_email(user: User, mailer, sender: str) -> None:
    mailer.send(build_welcome_email(user, sender))
```

```python
# test_welcome.py
import pytest
from welcome import User, send_welcome_email

class FakeMailer:
    def __init__(self):
        self.sent = []
    def send(self, msg):
        self.sent.append(msg)

def test_sends_one_welcome_email_to_the_user():
    mailer = FakeMailer()
    send_welcome_email(User("Ada", "ada@example.org"), mailer, "hello@example.com")
    [msg] = mailer.sent
    assert msg["To"] == "ada@example.org"
    assert msg["Subject"] == "Welcome aboard!"
    assert msg.get_content().startswith("Hi Ada,")

def test_refuses_header_injection():
    mailer = FakeMailer()
    with pytest.raises(ValueError):
        send_welcome_email(User("Eve", "eve@x.org\nBcc: all@x.org"), mailer, "hello@example.com")
    assert mailer.sent == []
```

Notes:
- **TLS:** calling `starttls()` with no arguments uses a context that doesn't check the server's certificate. Passing `ssl.create_default_context()` makes it check.
- **Timeout:** without one, a stalled server hangs the signup request. It's better to send from a background job that retries on `smtplib.SMTPException` or `OSError`, so a mail outage doesn't break signups.
- **Why not `mock.patch("smtplib.SMTP")`:** that test only repeats the calls you guessed `smtplib` needs, and it breaks on harmless refactors. Instead, test `SmtpMailer` once against a local SMTP server (for example `aiosmtpd`) and keep that test apart from the fast unit tests.
- **Wiring:** in your entry point, call `send_welcome_email(user, SmtpMailer("smtp.internal", username=..., password=...), "hello@ourapp.com")`.

**A check you can do by hand:** in the second test, the address contains a newline that would add a `Bcc:` header. The line `msg["To"] = ...` raises `ValueError: Header values may not contain linefeed or carriage return characters` before the mailer is called, so `mailer.sent` stays `[]`.

Sources: Freeman & Pryce, *Growing Object-Oriented Software*, pp. 69–70 (mock only types you own); Martin, *Clean Code* ch. 8 and 11 (wrap third-party code, pass dependencies in).