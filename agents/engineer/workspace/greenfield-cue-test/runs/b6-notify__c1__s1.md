# Recommendation: one notification service that teams report events to

## Assumptions

- Producers can attach a stable ID to each event (order ID, payment attempt ID).
- Transactional volume is modest (hundreds of thousands a day), but marketing campaigns may target all 5M users at once.
- Web users are reached by email for now. Web push and an in-app inbox come later.

## The core idea

Teams stop sending messages and start reporting what happened: "user 123, `order_shipped`, here is the data, idempotency key `order-889-shipped`." The service decides whether to send, on which channels, and with what wording. Both complaints come from each team making that decision separately, so moving the decision to one place is what fixes them.

## Components

1. **Type catalog.** Every notification type is registered with an owning team, a category (security, transactional, marketing), allowed channels, templates per channel and language, and a priority. Unregistered types are rejected.
2. **Preferences.** One store of per-user choices by category and channel, plus consent records (needed for SMS and GDPR). Security messages ignore opt-outs. Marketing respects them, and every marketing email carries a one-click unsubscribe header, which Gmail and Yahoo now require from bulk senders.
3. **Ingest API and queue.** Validate, write to a durable queue (Kafka or SQS, whichever you already run), return. Producers never wait on a provider.
4. **Orchestrator.** For each event: dedup, load preferences, pick channels, apply frequency caps and quiet hours (marketing only), render, and fan out to per-channel queues.
5. **Channel workers.** Call APNs/FCM, an SMS provider and an email provider. Buy delivery; don't build it.
6. **Delivery log.** One row per notification per channel, updated from provider callbacks. Use it to drop dead device tokens, to stop mailing hard-bounced addresses, and for support to answer "did they get it?"

## Duplicates

Dedup on the idempotency key with a conditional write (Redis `SET NX` with a TTL of a few days, or a DynamoDB conditional put) before fan-out. Dedup again in the channel worker on (notification ID, channel), because queues deliver at least once and a retry after a provider timeout will otherwise resend.

The service cannot catch two teams sending the same fact under different keys, and some of today's duplicates are probably exactly that. The fix is organisational: each type has one owning team, and the old sending code is deleted when that type moves over.

## Keep campaigns away from urgent messages

A campaign to 5M users must not delay a password-changed alert. Use separate queues and worker pools by priority, and rate-limit marketing. Send marketing email from a different subdomain than transactional email, so complaints about promotions don't push order emails into spam.

## Build vs buy

Six engineers can build the core above. They cannot also build a campaign tool with segmentation, scheduling and A/B tests. Build the API, catalog, preferences, dedup and routing; buy delivery.

Decide early whether campaigns run through your service or a marketing vendor (Braze, Customer.io). If a vendor, it must read your preferences service as the source of truth, or the opt-out problem comes back. Spend a week evaluating hosted or open-source orchestration (Knock, Courier, Novu) before building the orchestrator yourselves. It may save a quarter.

## Migration

Move one type at a time, starting with the ones users complain about. For each: register it, run the new path in shadow mode and compare with what the old code sent, switch over, delete the old code.

Seed preferences by merging opt-outs from every team's existing system, keeping the most restrictive choice. Losing an opt-out during migration is a legal problem, not only an annoyed user.

Rough sequence:

- **Months 1–3:** API, catalog, preferences, dedup, email and push. Migrate two or three transactional types.
- **Months 4–6:** marketing with unsubscribe and frequency caps, SMS, remaining types.
- **Later:** web push, in-app inbox, analytics.

## Decisions for you

- **Who owns wording.** I'd let product teams own their templates in the catalog, with the platform team owning the pipeline.
- **Channel policy per category.** For example, payment failed goes to push and email. SMS costs money per message and needs explicit consent, so I'd limit it to security messages at first.
- **Fallback** (push fails, then email). It adds complexity; skip it in v1.
- **Marketing in-house or vendor**, as above.
- **Personal data in payloads.** Prefer sending IDs and fetching details at render time. Decide how long delivery logs are kept.

## Watch out for

- No preference, cap or quiet hour may ever suppress a security message. Test this explicitly.
- Quiet hours need each user's time zone.
- Build localization in from the start; retrofitting templates is painful.
- The service becomes the critical path for security alerts. Give it an SLO and alerting from day one.
- Teams route around a platform that is hard to adopt. A client library and a short onboarding guide matter more than extra features.
