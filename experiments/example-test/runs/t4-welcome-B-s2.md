Keep `smtplib` inside one small class and pass that class in. The function then only builds a message and hands it over, so the unit test needs no network and doesn't have to mock `smtplib`.

```python
# welcome.py
import smtplib, ssl
from dataclasses import dataclass
from email.message import EmailMessage
from typing import Protocol

@dataclass(frozen=True)
class User:
    name: str
    email: str

class Mailer(Protocol):
    def send(self, msg: EmailMessage) -> None: ...

class SmtpMailer:
    """The only code that knows about smtplib."""
    def __init__(self, host, port=587, username=None, password=None, timeout=10.0):
        self.host, self.port, self.timeout = host, port, timeout
        self.username, self.password = username, password

    def send(self, msg: EmailMessage) -> None:
        with smtplib.SMTP(self.host, self.port, timeout=self.timeout) as smtp:
            smtp.starttls(context=ssl.create_default_context())
            if self.username:
                smtp.login(self.username, self.password)
            smtp.send_message(msg)

def build_welcome_email(user: User, sender: str) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = user.email
    msg["Subject"] = f"Welcome, {user.name}!"
    msg.set_content(f"Hi {user.name},\n\nThanks for signing up.\n")
    return msg

def send_welcome_email(user: User, mailer: Mailer, sender: str) -> None:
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
    send_welcome_email(User("Ada", "ada@example.com"), mailer, "hi@example.com")
    [msg] = mailer.sent
    assert msg["To"] == "ada@example.com"
    assert msg["Subject"] == "Welcome, Ada!"
    assert "Hi Ada," in msg.get_content()

def test_newline_in_name_cannot_inject_headers():
    with pytest.raises(ValueError):
        send_welcome_email(User("Eve\r\nBcc: x@evil.test", "eve@example.com"),
                           FakeMailer(), "hi@example.com")
```

- **Setup:** create the mailer once at startup, e.g. `SmtpMailer(os.environ["SMTP_HOST"], username=..., password=...)`.
- **Why a fake, not a mock:** the fake keeps the messages it was given, and the tests check those messages, not which calls were made. Changing how sending works won't break them. Mocking `smtplib` would tie the tests to a library you don't control. Test `SmtpMailer` itself with one slower integration test against a local SMTP server (aiosmtpd or Mailpit), kept out of the unit tests.
- **Names come from users.** `EmailMessage` refuses CR/LF characters in a header, which blocks header injection. The second test locks that in, so a switch to building the message from strings would fail it.
- **Failed sends** raise `SMTPException` or `OSError` to the caller. For signup, it's usually better to put the email on a queue with retries than to fail the signup request.

**Check by hand:** with `User("Ada", "ada@example.com")`, `mailer.sent` holds exactly one message, with To `ada@example.com` and Subject `Welcome, Ada!`. With the name `"Eve\r\nBcc: x@evil.test"`, the line that sets Subject raises `ValueError: Header values may not contain linefeed or carriage return characters`, and nothing is sent. To check this alone, run: `python3 -c "from email.message import EmailMessage; m=EmailMessage(); m['Subject']='a\r\nBcc: b'"`.

Sources: *Growing Object-Oriented Software* pp. 69–70 (only mock types you own); *Clean Code* ch. 8 and 11 (wrap third-party code, pass dependencies in).