## Key design decisions

**1. How teams send: direct call or queue**
- **Direct call:** simple, and bad requests are rejected immediately. But sending depends on the platform being up at that moment.
- **Queue:** teams are decoupled from the platform and nothing is lost during outages. But errors show up later.
- **Choice:** an API that checks the request, saves it to a durable queue and replies "accepted" (HTTP 202).

**2. Who decides channel and wording**
- **Each team decides:** flexible, but it brings back today's inconsistency.
- **Platform decides:** consistent, but every new message needs platform work.
- **Choice:** a central list of notification types. Each type sets its category, priority, channels, backup channel and templates. Teams send the type, user ID, data and an idempotency key (a unique ID that lets the platform spot repeats). Teams add new types through reviewed config.

**3. Stopping duplicates**
- Guaranteed exactly-once delivery isn't possible across push, SMS and email providers.
- **Choice:** accept that a message may be processed more than once, and check the idempotency key before every send (stored in Redis or DynamoDB for about 72 hours). Also block identical messages to the same user within a short window, which catches two teams sending the same thing.

**4. How detailed preferences are**
- **Per message type and channel:** most control, but a complicated settings screen.
- **Broad categories:** easier to use, less precise.
- **Choice:** three categories.
  - **Security:** can't be turned off.
  - **Transactional:** users pick channels.
  - **Marketing:** opt in per channel, with quiet hours and frequency limits.
- Store consent records and offer one-click unsubscribe, as GDPR, CAN-SPAM and the US texting law (TCPA) require.

**5. Build or buy**
- **Buy a full platform (Braze, Customer.io, Courier):** fast, with strong marketing tools. But it's priced per user and adds a second place where preferences live.
- **Build everything:** too much for six engineers.
- **Choice:** build a thin routing layer and buy delivery (APNs/FCM for push, SES/SendGrid for email, Twilio for SMS). If marketing later adopts a campaign tool, it must read your preference store.

**6. Keeping urgent messages fast**
- **One queue:** simple, but a 5-million-user promotion would delay "payment failed."
- **Choice:** separate high, normal and bulk queues, with rate limits for each provider.

**7. Backup channels**
- Falling back from push to SMS reaches more people, but every text costs money.
- **Choice:** set per message type. Marketing never falls back.

## Recommended design

```
Team services → Notification API → Queues (high | normal | bulk)
  → Router: dedupe → look up type → check preferences/quiet hours
      → fill template (user's language) → per-channel queues
  → Push / SMS / Email workers → providers
  ← provider callbacks → delivery log, cleanup of dead device tokens
```

- **Preference service:** the one source of truth, used by all three apps and by unsubscribe links.
- **Device registry:** push tokens for each device. Tokens are removed when Apple or Google report them invalid.
- **Templates:** versioned, translated, and editable without a code release.
- **Delivery log:** each user's message history, for support and metrics. Personal data is deleted after a set period.
- **Bulk sender:** splits marketing audiences into batches, applies frequency limits and spreads sends over time.

Use managed infrastructure (SQS or Pub/Sub, DynamoDB or Postgres) so six people can run it. For 5 million users, total volume is modest. The hard part is the sudden bursts from big promotions.

## Rollout

1. **Build the preference service first** and connect opt-out to the senders teams use today. This fixes the biggest complaint within weeks.
2. Build the API, router, push and email. Move transactional messages first (password changed, order shipped).
3. Move marketing over and add SMS.
4. Remove provider credentials from team services so nobody can bypass the platform.

## Risks

- **The platform slows teams down** → teams add new types themselves through config.
- **An outage blocks security alerts** → run across multiple availability zones and keep backup providers.
- **Users get too many messages overall** → a frequency limit per user across all teams.