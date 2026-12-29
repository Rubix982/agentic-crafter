"""style.dependencies-in, toward testable: pass collaborators in instead of creating them inside, so a test can hand in a fake
without any framework. Here the real mailer would need a network."""

class SmtpMailer:                      # the real thing: unusable in a unit test
    def send(self, to, body): raise ConnectionError("no SMTP server in tests")

# before: the function builds its own mailer, so a test cannot stop it reaching the network
def notify_before(user):
    SmtpMailer().send(user["email"], f"Hi {user['name']}")

# after: the caller (main, in production) chooses the mailer
def notify_after(user, mailer):
    mailer.send(user["email"], f"Hi {user['name']}")

class FakeMailer:
    def __init__(self): self.sent = []
    def send(self, to, body): self.sent.append((to, body))

if __name__ == "__main__":
    user = {"email": "ada@example.org", "name": "Ada"}
    try: notify_before(user); raise AssertionError
    except ConnectionError: pass                     # untestable without a server or patching
    fake = FakeMailer(); notify_after(user, fake)
    assert fake.sent == [("ada@example.org", "Hi Ada")]
    print("ok: the before version cannot run in a test; the after version is tested with a four-line fake")
