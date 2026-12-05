## Design decisions and trade-offs

**1. Transport abstraction (`NotificationChannel` interface)**
- *Interface:* you can swap transports and fake them in tests. The cost is an extra type and one more layer to read through.
- *Concrete class:* simpler. Until a second transport exists, the interface does little.

**2. A factory for each channel**
- *Factory:* builds instances lazily from config. That helps when instances are created on the fly with different settings.
- *Build once at startup:* simpler, and your config is static.
- *Bug:* `registry.get()` calls `create()` on every `notify()`, so the code creates a **new `SesClient` for every email** and never reuses a connection.

**3. String-keyed registry**
- *Registry:* lets config or plugins choose a channel at runtime. The cost is that a typo only shows up as an error (`no channel …`) when the code runs, and the call path is harder to follow.
- *Direct wiring:* the compiler checks it, and the code reads plainly. A registry pays off with many channels or third-party plugins, not with one.

**4. Channel chosen by `defaultChannel` in config**
- *Config switch:* lets someone change the channel without a deploy.
- *Problem:* the abstraction already has the wrong shape. `notify(userEmail, …)` passes an email address to whichever channel is selected. If you set the config to SMS, the SMS channel would receive an email address. Real SMS support needs a different recipient model (user → contact preferences), so this scaffolding wouldn't survive SMS anyway.

**5. Module-level singleton**
- *Singleton:* convenient. *Full dependency injection:* more explicit. A singleton is fine here as long as the SES client is passed in through the constructor, which keeps it testable.

## Answer

Yes, it's over-engineered. Replace it with one class that you build once:

```ts
export class EmailNotifier {
  constructor(private ses: SesClient, private from: string) {}

  async notify(userEmail: string, msg: Message): Promise<void> {
    await this.ses.sendEmail({
      from: this.from,
      to: userEmail,
      subject: msg.title,
      body: msg.body,
    });
  }
}

const { region, from } = appConfig.channels.email;
export const notifications = new EmailNotifier(new SesClient(region), from);
```

**What changes:**
- **Callers stay the same:** `notifications.notify(email, msg)` still works.
- **One `SesClient` for the whole process** instead of one per send.
- **Fails fast:** missing email config now causes an error at startup, not on the first notification.
- **Less config:** the registry and `defaultChannel` go away. You can later simplify the config to `appConfig.email`.
- **Testing:** `new EmailNotifier(stubSes, "noreply@test")`. If other code needs a fake notifier, have it depend on `Pick<EmailNotifier, "notify">` rather than `EmailNotifier`. Because the class has private fields, TypeScript won't accept a plain `{ notify }` object where the class type is expected.

**When SMS actually ships**, design it then, around the real requirements. Each user will probably pick their own channel, so the signature becomes something like `notify(user: User, msg)`, because the recipient is no longer just an email address. At that point:
- add a `Notifier` interface with `EmailNotifier` and `SmsNotifier` behind it;
- pick between them with a small `switch` based on the user's preference;
- add a registry or factory layer only if channels turn into plugins.

Getting from this version to that one is a small refactor. Keeping the current abstraction for a year costs more, especially since it doesn't fit SMS anyway.