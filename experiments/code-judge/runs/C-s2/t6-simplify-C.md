I'd collapse it to one class. Four types (interface, factory, registry, service) wrap a single SES call. Simplifying also fixes two real problems.

**What's wrong besides the size**

1. **A new SES client for every notification.** `notify` calls `registry.get`, which calls `factory.create`, which runs `new SesClient(...)` every time. That means credential lookup and connection setup per message. The client should be created once.
2. **A config typo only fails later.** If `defaultChannel` is `"emial"`, the app starts fine and throws `no channel emial` on the first notification in production. With one channel there's nothing to choose, so the setting can go.
3. **The general interface wouldn't survive SMS anyway.** `notify(userEmail, ...)` takes an email address, and `msg.title` becomes an email subject. An SMS channel needs a phone number and has no subject, so the interface would have to change when SMS arrives. The flexibility doesn't actually make that future change cheaper.

**Simplified**

```ts
type EmailSender = Pick<SesClient, "sendEmail">;

export class EmailNotifier {
  constructor(private ses: EmailSender, private from: string) {}

  async notify(toEmail: string, msg: Message): Promise<void> {
    await this.ses.sendEmail({
      from: this.from,
      to: toEmail,
      subject: msg.title,
      body: msg.body,
    });
  }
}

const { region, from } = appConfig.channels.email;
export const notifications = new EmailNotifier(new SesClient(region), from);
```

Callers still call `notifications.notify(email, msg)`, so they don't change. Code that names the `NotificationService` type needs a rename, or you can keep the old class name if you'd rather avoid the churn. You can also delete `defaultChannel` from the config, and flatten `channels.email` to `email` if nothing else reads it.

I kept the SES client as a constructor argument on purpose. That costs nothing, and because TypeScript checks types by shape, `Pick<SesClient, "sendEmail">` lets a test pass a plain object. No interface, factory or mocking library is needed:

```ts
test("sends title as subject", async () => {
  const sent: unknown[] = [];
  const n = new EmailNotifier({ sendEmail: async (m) => { sent.push(m); } }, "noreply@x.com");
  await n.notify("a@b.com", { title: "Hi", body: "Body" });
  expect(sent).toEqual([{ from: "noreply@x.com", to: "a@b.com", subject: "Hi", body: "Body" }]);
});
```

(If `Message` has more fields than these, fill them in.)

Building only for today is safe only if the code is easy to change later, and this test is what makes it easy. It pins down the one rule the class has (title becomes subject). So when SMS does arrive, you can reshape the code without guessing what it was supposed to do.

**When SMS actually ships**

Add an `SmsNotifier` next to this one. Only then decide the shared shape, because you'll know the real requirements, for example:
- whether the recipient is a `User` with contact preferences rather than a string;
- whether the message needs separate short and long versions;
- whether you send on one channel or several.

A one-method interface over the two concrete classes, picked with a plain `switch` or `if` where the app is wired up, will probably be enough. You likely won't need a registry or factories unless channels are loaded as plugins at runtime.

**What you lose**

You lose the ability to swap the channel through config without changing code. Nobody uses that today. If product does want "turn SMS on per environment" next year, a config value checked in that one setup spot will cover it.

Sources: Fowler, "Yagni" (holding back only works when code is easy to change); Kent Beck in *Refactoring* pp. 52–53 (layers added for flexibility that never came are pure cost); *Clean Code* p. 157 (pass dependencies in through the constructor).