Yes, it's over-engineered. You have one channel behind four abstractions: an interface, a factory interface, a factory, and a registry. Plus a config lookup that can only ever pick `"email"`. That collapses to one class:

```ts
export class NotificationService {
  constructor(private client: SesClient, private from: string) {}

  async notify(userEmail: string, msg: Message): Promise<void> {
    await this.client.sendEmail({
      from: this.from,
      to: userEmail,
      subject: msg.title,
      body: msg.body,
    });
  }
}

const { region, from } = appConfig.channels.email;
export const notifications = new NotificationService(new SesClient(region), from);
```

The exported `notifications` and `notify(userEmail, msg)` are unchanged, so call sites don't need to change. I haven't seen the rest of your codebase, so check for anything that builds `NotificationService` directly, like tests. Its constructor signature is different now.

**What you can delete** (if nothing else uses them): `NotificationChannel`, `ChannelFactory`, `EmailChannelFactory`, `ChannelRegistry`, `ChannelConfig`, and `AppConfig.defaultChannel`. You could also flatten `appConfig.channels.email` to `appConfig.email`, but that's optional churn.

**Behavior changes to know about:**

1. **The SES client is now created once, not on every send.** The old code ran `registry.get()` → `factory.create()` → `new SesClient(...)` on every `notify` call. You were probably paying for a new client and losing connection reuse on each email, so this is likely a small bonus fix.
2. **Config errors show up at startup.** Missing email config used to blow up on the first `notify` call. Now it fails when the module loads. That's usually what you want.
3. **`defaultChannel` is ignored.** Before, setting it to anything other than `"email"` threw `no channel X` at runtime. That failure mode is gone.

**Why not keep the interface "for when SMS comes"?** Because it's very likely the wrong interface. Notice that `NotificationService.notify` already takes a `userEmail`. The "generic" layer was email-shaped all along. SMS will need:

- a phone number, not an email, so the caller has to resolve recipients differently
- no subject line, so `msg.title` means nothing
- length limits, maybe a different message template entirely
- probably per-user channel preference, not a global `defaultChannel`

So `send(to: string, msg: Message)` would need a redesign anyway. An abstraction built before you have a second case usually encodes guesses about it, and those guesses tend to be wrong.

**If SMS does arrive**, the refactor is small and you'll be doing it with real requirements:

```ts
interface Notifier { notify(user: User, msg: Message): Promise<void>; }
class EmailNotifier implements Notifier { /* the class above */ }
class SmsNotifier implements Notifier { /* ... */ }

function notifierFor(user: User): Notifier {
  return user.prefersSms ? sms : email;
}
```

That's maybe an hour of work. A plain `switch` or ternary covers two or three channels fine. You'd only need a registry if channels were plugins loaded at runtime, and nothing here suggests that.

**On testability:** you don't lose anything. You can still inject a fake `SesClient` through the constructor, which was the only useful seam the old design had.