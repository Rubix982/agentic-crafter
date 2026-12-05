I agree, it's over-engineered. There's one implementation behind an interface, a factory and a registry, all chosen by a config string. The string lookup also hides two problems:

1. **It creates a new `SesClient` on every `notify` call.** `registry.get` calls `factory.create` each time, so every message builds a fresh SDK client. You'd normally build one and reuse it.
2. **The abstraction wouldn't work for SMS anyway.** `notify` takes `userEmail` and passes it on as `to`. Set `defaultChannel` to `"sms"` and you'd be texting an email address. When SMS arrives, the input will probably be a user with contact preferences, not a string. Since nobody knows that shape yet, guessing it now is the wrong call.

Here's the simplified version:

```ts
export class EmailNotifier {
  // Pick<> lets a test pass a plain object with sendEmail; no interface or mock library needed.
  constructor(
    private ses: Pick<SesClient, "sendEmail">,
    private from: string,
  ) {}

  async notify(to: string, msg: Message): Promise<void> {
    await this.ses.sendEmail({ from: this.from, to, subject: msg.title, body: msg.body });
  }
}

// Wiring: the one place that reads config and builds the SES client.
const { region, from } = appConfig.email;
if (!region || !from) {
  throw new Error("appConfig.email.region and appConfig.email.from are required");
}

export const notifications = new EmailNotifier(new SesClient(region), from);
```

Callers still call `notifications.notify(userEmail, msg)`, so nothing else changes. In config, `defaultChannel` and the `channels` map go away. If you'd rather not touch the config file yet, read `appConfig.channels.email` instead.

**What I kept and why**

- **SES stays inside one class.** Callers never see `SesClient` or its request shape. A future SDK upgrade or provider change touches one file. That's the useful part of the old design, without the factory and registry around it.
- **The client is passed in, not created inside the class.** That costs nothing and makes tests easy:
  ```ts
  const sent: any[] = [];
  const n = new EmailNotifier({ sendEmail: async (m) => { sent.push(m); } }, "noreply@x.com");
  await n.notify("a@b.com", { title: "Hi", body: "…" });
  expect(sent[0]).toMatchObject({ to: "a@b.com", subject: "Hi" });
  ```
- **Config errors now show up at startup.** Before, a missing entry or a typo in `defaultChannel` only failed on the first notification, possibly in production. Now the app refuses to start.

**When SMS actually ships**

Add `interface Notifier { notify(...): Promise<void> }` and an `SmsNotifier`, and choose between them at the wiring line. TypeScript checks shapes, not declared interfaces, so `EmailNotifier` will satisfy the new interface without edits, and callers typed against `notifications` won't change. It's maybe an hour of work, and you'll do it knowing what SMS really needs (phone numbers, opt-in, per-user channel choice) instead of guessing a year early. What makes waiting safe is having a test like the one above.

**One judgement call:** some teams would keep a `Notifier` interface now so callers depend on an abstraction from day one. With one implementation and TypeScript's shape-based types, I don't think it's worth it. It's cheap either way, though, so if your team likes that convention, keep it.

Sources: Fowler, "Yagni"; Refactoring (1st ed.), pp. 52–53, on indirection that doesn't pay for itself; Clean Code ch. 8, on keeping third-party code behind one boundary; The Pragmatic Programmer, "Crash Early".