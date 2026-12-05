# Recommendation: one central notification service

Build one service that handles every message sent to users. Product teams say **what happened**. The platform decides **whether, how and when** to tell the user. Build the decision layer yourselves and pay external providers for the actual sending.

## 1. Teams send events, not messages

Teams call one API or publish to a queue:

`notify(type="order_shipped", user_id, data, idempotency_key="order-123-shipped")`

- Every notification type is registered in a catalog with its owning team, category (security, transactional or marketing), allowed channels, templates and priority.
- **Each type has exactly one owner.** This fixes one cause of duplicates: two teams both sending "order shipped."
- Teams no longer choose channels or write email HTML.

## 2. Processing steps

1. **Remove duplicates** using the idempotency key (Redis with an expiry, plus a unique database constraint). This stops double sends caused by retries.
2. **Check the user's preferences.**
3. **Pick channels** using rules for each type. For example: password changed goes to email and push, always. Order shipped goes to push, or to email if the user has no device. Don't send the same message on every channel by default. Users also see that as a duplicate.
4. **Fill in templates** for each channel and language. Templates are versioned and can be edited without a code release.
5. **Queue each channel separately.** Workers then call the providers.

## 3. Preferences: the fix users will notice

- Store preferences in one place, per user, per category and per channel. Show one settings screen on iOS, Android and web.
- Every marketing email gets a one-click unsubscribe link (List-Unsubscribe header). "STOP" replies to texts are handled automatically.
- Users can't turn off security messages or essential order messages. Marketing needs opt-in where the law requires it (GDPR, and TCPA for marketing texts).
- Add quiet hours and frequency limits for marketing.

## 4. Delivery

- **Use providers for sending.** Push goes through APNs, FCM and Web Push. Text messages go through something like Twilio, email through SES or SendGrid. Put each provider behind an adapter so you can switch later.
- **Separate urgent and bulk traffic.** A promotion sent to 5 million users must never delay a "password changed" alert. Give each its own queues, workers and rate limits. Send marketing email from a separate domain or IP so spam complaints don't hurt delivery of transactional email.
- Retry with increasing delays and keep a queue for failed messages. Act on provider feedback: delete dead device tokens, stop emailing addresses that bounce, and respect spam complaints.
- Keep a contact registry: device tokens per app install, plus verified email addresses and phone numbers.

## 5. Visibility

Log every step of each notification: accepted, removed as a duplicate, blocked by preferences, sent, delivered, failed. Support can then answer "why did I get this twice?" Set targets, for example: security alerts delivered within 30 seconds.

## 6. Marketing campaigns

A campaign means picking a user segment and then making millions of `notify` calls through the bulk queue. **Consider buying a marketing tool** (Braze, Iterable or Customer.io) for segments and A/B tests, connected to your preference store. Six engineers shouldn't also build a campaign tool.

## Scale

5 million users is modest. A managed queue (SQS or Kafka), Postgres for the catalog, preferences and log (log split by date), Redis for duplicate checks, and workers you can add as needed. Nothing unusual is required.

## Rollout (about two quarters)

- **Phase 1 (6–8 weeks):** core API, duplicate checks, preferences, email and push, one pilot type. Ship the settings screen and unsubscribe first. Promotions are the biggest complaint and carry legal risk.
- **Phase 2:** move marketing over first, then each transactional type team by team. Add text messages.
- **Phase 3:** take provider credentials away from product teams. If you skip this, old sending code comes back and so do the duplicates.

**Team split:** 2 on the core API and pipeline, 2 on channels and providers, 1 on preferences and the settings screens, 1 on monitoring and helping teams migrate.

## Main risks

- Teams labelling marketing as "transactional" to get around opt-outs. The platform team and legal approve the category when a type is registered.
- Badly designed idempotency keys. Publish clear guidelines and review keys when each type is registered.