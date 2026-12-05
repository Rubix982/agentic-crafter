Yes, it's over-engineered. Four types and a registry that looks things up by name exist to support one implementation. Here's what I'd ship:

```ts
export class EmailNotifier {
  constructor(private ses: SesClient, private from: string) {}

  async notify(to: string, msg: Message): Promise<void> {
    await this.ses.sendEmail({ from: this.from, to, subject: msg.title, body: msg.body });
  }
}

// Setup: the only code that reads config
export const notifications = new EmailNotifier(
  new SesClient(appConfig.email.region),
  appConfig.email.from,
);
```

Callers still call `notifications.notify(userEmail, msg)`, so no other code changes. You can remove `defaultChannel` and the `channels` map from `AppConfig`. If other teams or deploy scripts also use that config, do it as a separate change.

**What goes, and why**
- **`ChannelRegistry`, `ChannelFactory`, `EmailChannelFactory`, and the `NotificationChannel` interface with its one class.** In *Refactoring* (pp. 52–53), Kent Beck says a layer of indirection has to earn its place: by sharing logic, by separating what code does from how, or by keeping a likely change in one spot. If it does none of these, he calls it "parasitic." These layers earn nothing. Their only visible effect is that a typo in config becomes a `no channel X` error at runtime.
- **A hidden cost:** `registry.get` calls `factory.create` on every `notify`, so you were building a new `SesClient` for each email. Now one client is created at startup.

**What stays, and why**
- **SES is used in one class only.** *Clean Code* (ch. 8, p. 120) says to keep "very few places in the code" that refer to an outside library. No other file imports `SesClient`.
- **The client is passed in, not created inside the class.** *Clean Code* (p. 157) and *Growing Object-Oriented Software* (p. 54) both argue for this. Tests can pass in a fake `{ sendEmail }` with no mocking framework. TypeScript only checks the object's shape, so you don't need an interface for that.

**Why not keep it "for SMS"**
Fowler's YAGNI ("you aren't gonna need it") essay lists the costs of building for a guessed feature: the effort now, extra complexity that every later change has to carry, and, if the guess was wrong, the cost of fixing it. This guess already looks wrong:
- `send(to: string, …)` takes an address. SMS needs a phone number, which is a different field on the user.
- `Message.title` has no place in an SMS, and SMS has length limits.
- `defaultChannel` applies to the whole app. Real multi-channel setups are usually per user ("text me, don't email me"), and that's a different design.

So the abstraction would need rework anyway. Sandi Metz's point applies: duplicated code is cheaper than the wrong abstraction, and the more machinery a wrong abstraction has, the more important it looks, so people keep extending it.

When SMS is actually needed, the change is small. Pull a `Notifier { notify(user, msg) }` interface out of `EmailNotifier`, add `SmsNotifier`, and pick one at setup or per user. That's about 20 lines, written once you know what SMS needs.

**The other side of the argument**
*Clean Code*'s Open-Closed Principle (p. 149) and *Clean Architecture*'s Dependency Inversion Principle would keep an interface now, so a new channel is added as new code without editing the old. That's reasonable if a second channel is signed and coming soon, but "maybe next year" isn't that. The rule I'm using, "add the interface when the second channel exists," is my reading, not something those books say.

**One condition**
Fowler says YAGNI "is only a viable strategy if the code is easy to change." So add one test first: give `notify` a fake SES and check that it maps `title→subject`, passes `body` through and sets `from`. With that test in place, adding the interface later is a quick, safe refactor.