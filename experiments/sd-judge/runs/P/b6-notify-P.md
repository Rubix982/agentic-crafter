## Main design decisions and trade-offs

**1. How teams call the service.** A synchronous API is simple and returns errors right away, but every caller then depends on the service being up. A queue absorbs traffic spikes and decouples teams, but problems are harder to trace. *Choice:* a thin API that checks the request, puts it on a queue and replies "accepted" (HTTP 202).

**2. What teams send.** Teams could send finished messages. That's flexible, but it keeps today's chaos. Or they send typed requests such as "`order_shipped` for user 42, with this data", and the platform writes the actual message. That gives consistency and lets the platform enforce rules, but teams depend on a shared template catalogue. *Choice:* typed requests.

**3. Preference model.** A single on/off switch is simple, but users who want to stop promotions also lose order updates. A grid of categories by channel is precise but needs more settings UI. *Choice:* three categories (security, which can't be turned off; transactional; marketing), each settable per channel.

**4. Stopping duplicates.** Matching similar content within a time window catches careless repeats, but can also block legitimate ones. A unique key from the sender (an "idempotency key") is exact, but teams must always supply it. *Choice:* a required key, e.g. `order-123:shipped`.

**5. Channel choice.** Sending on every channel is reliable but noisy, and text messages are expensive. Per-type rules with fallbacks are quieter. *Choice:* rules, e.g. push, else email. Text messages only for security and urgent payment problems.

**6. Build vs. buy.** All-in-one products (Braze, Customer.io, Courier) are fast to adopt but costly at 5M users and hard to leave. Building on basic providers (Apple/Google push, SES/SendGrid, Twilio) gives control but means more work. *Choice:* buy the delivery, build the coordination layer. Six engineers can do that well.

**7. Isolation.** One queue is simpler. Separate priority lanes mean a 5M-user promotion never delays a password-change alert. *Choice:* separate lanes.

## Recommended architecture

```
Teams → Notification API → Router → channel queues → senders → providers
                              ↑                                  │
              Preferences / Contacts ←──── delivery feedback ────┘
```

- **API and client library:** checks the request against the template catalogue, rejects repeated keys (keys kept in Redis or DynamoDB for 72 hours), then queues it. Queues may deliver a message twice, but the key check means users get it once. This fixes the duplicate complaint.
- **Template catalogue:** each notification type lists its owning team, category, channels and translated templates. Marketing templates must include an unsubscribe link.
- **Router:** loads the user's preferences and contact details, then applies consent, frequency limits (e.g. at most one promotional push a day) and quiet hours in the user's time zone. It then picks channels and builds the message.
- **Preference service:** the single source of truth, behind the app settings screens and one-click email unsubscribe. Any marketing tool must read it too, or "can't turn off promotions" comes back.
- **Contact store:** device tokens, verified emails and phone numbers. Cleaned automatically when emails bounce, tokens expire or users reply "STOP" to a text.
- **Delivery log:** status of each message on each channel, so support can answer "did they get it?"
- **Campaign sender:** sends promotions to large audiences in slowed-down batches on the low-priority lane.

The scale is moderate: 5M pushes in an hour is about 1,400 a second. Managed queues (SQS or hosted Kafka) and Postgres are enough. Don't over-engineer.

**Legal:** marketing email needs consent in the EU (GDPR) and a working unsubscribe everywhere (CAN-SPAM, plus Gmail/Yahoo rules for bulk senders). Marketing text messages need separate written opt-in in the US (TCPA).

## Rollout

1. **Months 1–3:** preference service, unsubscribe, email and push. Move marketing first because it's the biggest complaint.
2. **Months 3–6:** move order, payment and security messages over one team at a time. Switch off each team's old sending code as it moves, or duplicates continue.
3. **Later:** text messages, fallback rules, an in-app inbox.

**Team split:** two engineers on the API and router, two on channels and provider feedback, one on preferences and the settings screens, one on the client library, migration support and monitoring.

**Biggest risk:** getting every team to switch, more than the technology. Set a deadline, then revoke team-level provider credentials so nobody can send directly anymore.