I'd build the message in a pure function and put SMTP behind a small class you own. That class gets passed in, so the test can use a short fake instead of patching `smtplib`.

```python
# welcome.py
import smtplib
from dataclasses import dataclass
from email.message import EmailMessage
from typing import Protocol

class Mailer(Protocol):
    def send(self, msg: EmailMessage) -> None: ...

@dataclass(frozen=True)
class SmtpMailer:
    host: str
    port: int
    username: str
    password: str
    timeout: float = 10.0  # without one, smtplib can block indefinitely

    def send(self, msg: EmailMessage) -> None:
        with smtplib.SMTP(self.host, self.port, timeout=self.timeout) as smtp:
            smtp.starttls()
            smtp.login(self.username, self.password)
            smtp.send_message(msg)

def build_welcome_email(name: str, to: str, sender: str) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = to
    msg["Subject"] = "Welcome aboard"
    msg.set_content(f"Hi {name},\n\nThanks for signing up.\n")
    return msg

def send_welcome_email(mailer: Mailer, name: str, to: str,
                       sender: str = "hello@example.com") -> None:
    mailer.send(build_welcome_email(name, to, sender))
```

```python
# test_welcome.py
import pytest
from welcome import build_welcome_email, send_welcome_email

class FakeMailer:
    def __init__(self):
        self.sent = []
    def send(self, msg):
        self.sent.append(msg)

def test_sends_one_welcome_email_to_the_new_user():
    mailer = FakeMailer()
    send_welcome_email(mailer, "Ada", "ada@example.org", sender="hi@acme.test")
    [msg] = mailer.sent
    assert msg["To"] == "ada@example.org"
    assert msg["From"] == "hi@acme.test"
    assert msg.get_content() == "Hi Ada,\n\nThanks for signing up.\n"

def test_rejects_newline_in_address():
    with pytest.raises(ValueError):
        build_welcome_email("Ada", "ada@example.org\nBcc: x@evil.test", "hi@acme.test")
```

Notes:
- **The test checks the message, not the calls.** It looks at what was sent, not which `smtplib` calls were made. Switching to SSL on port 465 or reusing connections won't break it.
- **Fake only your own types.** Mocking `smtplib.SMTP` directly would tie the test to how the library works inside. Give `SmtpMailer` its own integration test against a local SMTP server (aiosmtpd or MailHog), in a separate, slower test suite.
- **Header injection:** the user's name goes in the body, not the Subject. `EmailMessage` raises `ValueError` if a header contains a newline (CR or LF), and the second test makes sure it still does. A crafted address therefore can't sneak in a `Bcc:` line.
- **SMTP errors are allowed to propagate.** Send the email from a queued job rather than inside the signup request. That way a mail outage doesn't fail signups, and the job can retry.

To check by hand: `build_welcome_email("Ada", "a@x.org", "hi@acme.test").get_content()` should return `'Hi Ada,\n\nThanks for signing up.\n'`. `set_content` keeps the text as given and only adds a newline if it's missing.

Sources: Freeman & Pryce, *Growing Object-Oriented Software* (mock only types you own); Feathers, *Working Effectively with Legacy Code* (keep network tests separate).