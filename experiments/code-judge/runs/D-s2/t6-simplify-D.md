Yes, you can simplify it. Everything between `NotificationService` and `SesClient` exists for channels you don't have. The interface, factory and registry all serve a single implementation, and the string lookup means a config typo only shows up when the code runs. Here it is with those layers removed:

```ts
export class NotificationService {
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

const email = appConfig.channels.email;
if (!email) throw new Error("appConfig.channels.email is missing");
export const notifications = new NotificationService(new SesClient(email.region), email.from);
```

Callers still write `notifications.notify(userEmail, msg)`, get the same `Promise<void>`, and see SES errors the same way.

**What I kept on purpose:**
- **The class.** It's the only place that knows about SES, so changing provider or adding SMS later touches one file. Don't go further and call `sesClient.sendEmail` straight from callers.
- **Passing the client into the constructor.** A test can pass `{ sendEmail: jest.fn() }` without mocking modules. Write that test now. Dropping the extension points only pays off if the code is cheap to change later, and a test is what makes it cheap.
- **The name `notify`.** It says what the caller wants, not how it's done, and costs nothing to keep.

**What changes, so you're not surprised:**

1. **One SES client instead of one per send.** The old `notify` went registry → factory → `new SesClient(...)` on every call, so each email paid for client setup again (credential lookup, a new HTTP connection pool). The extra layers hid this.
2. **Config is read once, at startup.** Before, a missing `channels.email` blew up on the first send with `Cannot read properties of undefined`. Now it fails at boot with a clear message. That's usually better, but if anything reloads `appConfig` while the app is running, this version won't pick up the change.
3. **`defaultChannel` is ignored.** Today, if it's set to anything other than `"email"`, every send throws `no channel X`. Now email always goes out. Delete the key from config so nobody thinks it still does something.
4. **Constructor signature.** Anywhere that builds `NotificationService` itself (tests, probably) changes from `(registry, config)` to `(sesClient, from)`.

**When SMS actually arrives,** add the abstraction then, shaped by the real second case. The current design already guessed wrong once: the channel interface takes a generic `to: string`, but `notify` takes `userEmail`, so the "generic" layer was never generic. Real SMS will settle the open questions: what identifies the recipient, whether users choose their channel, whether some messages go to both. Most likely the answer is a small `Channel` interface with two implementations passed into `NotificationService`. A registry of factories only earns its place if channels are picked by name from config while the app runs. Building it now means guessing those answers and carrying the guess through every change until then.

Sources: Fowler, "Yagni"; Kent Beck on indirection that doesn't pay for itself, *Refactoring* pp. 52–53; *Clean Code* pp. 120 and 157.