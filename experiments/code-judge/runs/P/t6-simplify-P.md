## Design decisions and trade-offs

1. **The `NotificationChannel` interface.** It gives you a place to swap transports or plug in a fake for tests, at the cost of one more type. With only one implementation it doesn't buy much. TypeScript checks types by shape, so you can pull out an interface later in minutes without touching any callers.

2. **Factory plus a registry keyed by strings.** This lets config pick the channel at runtime and lets new channels register themselves. The cost is two extra layers, plus you lose type safety: a typo like `"emial"` throws at runtime instead of failing to compile. It's only worth it if channels get added without a code deploy, or by outside teams. Neither is true here.

3. **Building a channel on every call.** `registry.get` runs the factory on every `notify`, so each notification creates a new `SesClient`. That means credentials get looked up again and connections aren't reused. It looks like an accident of the factory design rather than a choice. Building the client once at startup is cheaper, and bad config fails right away instead of on the first send.

4. **`defaultChannel` chosen by config.** This lets you switch transports without a code change. With one transport, the setting has exactly one valid value, so it's just another way to misconfigure things.

5. **The recipient is `userEmail: string`.** This is the giveaway. The supposedly channel-agnostic service already takes an email address. SMS needs a phone number, probably per-user preferences, and maybe sending to several channels at once. So the abstraction is built for a future it doesn't actually fit.

6. **Passing dependencies into the constructor plus one exported instance.** Keep this. It makes testing easy and keeps call sites simple.

## Answer

Yes, simplify it. Collapse it into one class and keep the public `notifications.notify(email, msg)` API so callers don't change:

```ts
type EmailSender = Pick<SesClient, "sendEmail">;

export class NotificationService {
  constructor(private ses: EmailSender, private from: string) {}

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
export const notifications = new NotificationService(new SesClient(region), from);
```

What changed:
- Removed `ChannelFactory`, `EmailChannelFactory`, `ChannelRegistry` and the `defaultChannel` lookup.
- There's now one `SesClient` for the whole process instead of one per notification.
- Typing the dependency as `Pick<SesClient, "sendEmail">` keeps it easy to test: pass `{ sendEmail: stub }` instead of mocking the whole SDK.
- Optional: flatten `appConfig.channels.email` to `appConfig.email` and remove `defaultChannel` from config.

**When SMS actually arrives,** the real question will be "how do we reach this user?", not "which transport is the default?" A likely shape then:

```ts
interface Channel { send(user: User, msg: Message): Promise<void>; }
```

with routing based on each user's preferences. Getting there from the code above is a small refactor: extract the interface and change the recipient type. You'll also be designing it with real requirements in hand (opt-in, fallback, rate limits) instead of guessing a year out. The current registry wouldn't save you any of that work, because it hedges on the wrong thing. Adding the abstraction later is cheap, but keeping it now costs every person who reads this code.

**One caveat:** if there's a near-term plan to switch email providers (say SES to SendGrid) through config without a deploy, keep a thin interface around the provider. That's a different concern from email vs. SMS, and it still doesn't need a registry or factories.