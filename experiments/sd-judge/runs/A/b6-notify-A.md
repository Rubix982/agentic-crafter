I'd build one central notification service. Teams send it events like "order shipped", and the platform decides whether, how and when to tell the user. Teams stop calling email, SMS and push providers directly.

**1. Architecture**

```
Team services → Notification API → Queue → Orchestrator → Channel workers → Providers
```

- **Notification API:** `POST /notifications {type, user_id, idempotency_key, data}`. It accepts requests asynchronously and returns 202.
- **Type catalog:** every notification type is listed in a reviewed git repo. Each entry has an owner team, a category (security, transactional or marketing), allowed channels, priority and translated templates. Teams own the content and the platform owns the delivery.
- **Orchestrator:** checks for duplicates → checks preferences → picks channels → applies frequency limits and quiet hours → fills in templates → queues each channel.
- **Channel workers:** thin adapters for push (APNs/FCM), SMS and email providers. They handle retries, provider rate limits and delivery receipts. They also remove dead device tokens and stop sending to addresses that bounce.

Use separate high-priority and bulk queues. That way a promotion to 5 million users never delays a "password changed" alert.

**2. Ending duplicates**

- Callers must send an idempotency key (e.g. `order-123:shipped`), and the platform drops repeats. Queues can deliver a message twice, so workers check again before sending.
- Each type has one owner team and fixed channels. Two services can't both send "order shipped," and it won't go out by both email and push unless you choose that.
- Most duplicates today probably come from separate team systems sending the same message. Migrating a team means deleting its old sending code, not running both side by side.

**3. Preferences that work**

- A preference service stores each user's settings per category and channel. One settings screen shows them on iOS, Android and web.
- Security messages can't be turned off. Transactional messages are on by default. Users control marketing, and it's opt-in wherever the law requires (GDPR in Europe, TCPA for US texts).
- Unsubscribes are handled in one place: one-click email unsubscribe (Gmail and Yahoo require it from bulk senders) and SMS STOP replies.
- Check preferences when sending, not when the request arrives, so opt-outs take effect immediately.

**4. Operations**

- A per-user log shows what was sent, what was blocked and why, and whether it was delivered. Support will use it daily.
- Dashboards per type and channel show delivery, bounce and opt-out rates. Keep a backup email and SMS provider in case one fails.
- Every SMS costs money. Use it only for critical messages, or as a fallback when push fails.

**5. Build vs. buy**

Six engineers shouldn't build delivery infrastructure. Use FCM/APNs, SES or SendGrid, and Twilio or similar. Build the thin core yourselves (API, catalog, preferences, duplicate checks, log), because it's closely tied to your user data. Marketing will soon want audience targeting, scheduling and A/B tests, which is a whole product. Look at Braze, Customer.io or the open-source Novu for that, but send everything through your preference checks.

**6. Rollout**

1. Build the preference service, the settings screen and email. Move marketing first: it causes the most complaints and carries the most legal risk.
2. Move transactional email and push, one team at a time. Run the new system alongside the old one without sending, compare the results, then switch over.
3. Add SMS, fallback rules and frequency limits.
4. Take away teams' direct access to the providers. Otherwise the old code never gets removed.

**Team split:** two engineers on the API and orchestrator, two on channels and providers, one on preferences and client libraries, and one on monitoring and helping teams migrate.

**Biggest risk:** the hard part is getting every team to move over, not the technology. Make the platform the easiest option (a client library and self-service templates), and get leadership to set a shutdown date for the old systems.