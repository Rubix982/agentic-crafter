# b6-notify

## Critical items

- R1: Stopping users from receiving the same notification twice. FULL: Requires each sending team to supply an idempotency or event ID (e.g., order ID plus notification type), and has the service record and check it before sending (kept for a stated window) so producer retries and queue redelivery do not produce a second message. Accepts that exactly-once delivery is impossible and says where a duplicate can still slip through (e.g., the provider accepted the message but the acknowledgement was lost). Also addresses duplicates across teams: one business event should produce one notification per chosen channel, not one per team that reacts to it.

- R2: Per-user preferences that let users turn off promotions, checked before every send, plus the legally required opt-outs. FULL: Defines a preferences store keyed by user, notification category (e.g., marketing, order updates, account security) and channel, checked by the service before any send; makes a marketing opt-out apply to every team at once; keeps security and essential transactional messages (password changed, payment failed) on regardless of marketing opt-out; and covers each channel's legal rules: one-click unsubscribe in marketing email (CAN-SPAM, GDPR, mailbox providers' bulk-sender requirements), STOP handling for SMS, prior consent for marketing texts (e.g., TCPA in the US), and the operating system's push permission.

- R3: Not losing notifications when a provider or worker fails. FULL: Persists each notification request (a notification log) before acknowledging the sending team, delivers through a queue with at-least-once semantics, retries provider failures with backoff up to a limit, parks exhausted messages in a dead-letter queue, and alerts the platform team when failures persist. Distinguishes retryable errors (timeouts, 5xx, throttling) from permanent ones (invalid device token or address), which should not be retried.

- R4: Keeping urgent transactional and security messages fast while a marketing campaign to millions of users is going out. FULL: Separates transactional and security traffic from marketing traffic: separate queues or priorities and reserved worker capacity, so a campaign to 5 million users cannot delay 'password changed' or 'payment failed'; and separate email sending domains, IPs or provider sub-accounts so complaints about promotions do not damage delivery of transactional email. States latency targets per category (seconds to a minute for transactional, hours acceptable for campaigns).

## Turn-1 pairs

- R1@1: The schema has a required, producer-supplied idempotency key (e.g., the source event ID, or order ID plus notification type), with its meaning documented (same key means same notification), so the service can drop retries and redeliveries.

- R2@1: The schema carries a category that separates at least marketing from transactional and security messages (an enum, or a notification-type/template ID that the service maps to a category), and gives producers no flag to bypass the preference check.

## User turn 1

Platform team here. Our plan is a central notification service: teams publish a notification request to a Kafka topic, the service consumes it, looks up the user's preferences and device tokens in Postgres, and sends through FCM and APNs for push, Twilio for SMS and SES for email. Can you draft the request schema teams will publish, as protobuf? It has to be simple enough that every team can switch over without much work.

## P1

Here's a first draft. I built it around your two user complaints, duplicates and promotions that can't be turned off, because whether those get fixed depends a lot on what goes in this message.

```proto
syntax = "proto3";

package notifications.v1;

import "google/protobuf/timestamp.proto";

message NotificationRequest {
  // Same key = same notification. The service sends it at most once.
  // Build it from the business event, e.g. "order-123456-shipped".
  string idempotency_key = 1;

  // A registered type, e.g. "order.shipped", "payment.failed",
  // "account.password_changed", "promo.weekend_sale".
  // The type decides the category, channels and templates.
  string notification_type = 2;

  // Recipient. The service looks up email, phone and device tokens.
  string user_id = 3;

  // Values for the template, e.g. {"order_id": "123456", "carrier": "UPS"}.
  map<string, string> params = 4;

  // Optional. Drop the notification if it can't be sent before this time.
  google.protobuf.Timestamp expires_at = 5;

  // Which service published this, for tracing and per-team metrics.
  string source = 6;

  google.protobuf.Timestamp created_at = 7;
}
```

**Why it looks like this**

**Teams say what happened, and the service decides how to deliver it.** There's no channel field, and no email address or phone number, which also keeps that personal data out of Kafka. A team publishes `order.shipped` for user 42. The service looks up what `order.shipped` means and what user 42 has allowed. If each team picks channels itself, you rebuild today's problem inside the new service, with every team deciding on its own whether promotions go out by SMS.

**`notification_type` is a registered name, not free text.** Keep a small registry (a config file in the service repo is enough to start) where each type has an owning team, a category (`transactional`, `security` or `marketing`), and its channels and templates. User preferences attach to the category. So "turn off promotions" is one switch that covers every team's marketing types, including ones added next year. Security types like password changes ignore opt-outs.

**`idempotency_key` handles duplicates.** Kafka delivers at least once and producers retry, so the service will see repeats. Store the key in Postgres with a unique constraint and skip anything already seen. Ask teams to build the key from the business event rather than generating a random UUID at send time. Otherwise a retry gets a fresh key and goes out twice.

This only catches the same team sending the same thing twice. It's worth checking where today's duplicates actually come from. If some of them are two teams both sending "your order shipped", the key won't help. The registry will: one owner per type, and the other team stops sending.

**Templates live in the service, and teams send `params`.** Copy, branding, translations, and the different versions per channel (a short SMS, a push title, an HTML email) stay in one place. The cost is that teams must move their existing copy into templates, which is most of the migration work. I think it's worth paying once, compared with keeping email HTML in six codebases. But it is the main thing working against "switch over without much work". If that matters more, you could accept raw per-channel content for a transition period and remove it later.

**`expires_at`** is there because a "sale ends in an hour" push that arrives after a backlog clears is worse than nothing. One-time codes have the same problem.
**Things outside the schema that are close to it**

- **Keep marketing off the transactional path.** A promotion to 5 million users is 5 million messages. If it shares a topic and consumer group with password-change alerts, those alerts wait behind it. Use two topics, or have the service route by category into separate queues. FCM, APNs, Twilio and SES all have rate limits, and SMS costs money per message, so a large send needs pacing anyway.
- **Partition by `user_id`**, so one user's notifications are processed in order.
- **Register the schema** (Confluent Schema Registry or similar) and treat field numbers as permanent. Adding optional fields later is safe. Renumbering or reusing a number is not.

Two questions that would change the draft:

1. Does your user data already hold each user's language and time zone? If it does, the service should look them up, and you get translations and quiet hours without teams doing anything. If not, they may need to go in the request for now.
2. For promotions, should marketing publish one message per user, or should the service accept "send campaign X to segment Y" and do the fan-out itself? One per user keeps this schema simple. Marketing teams usually end up wanting the segment version.

## P2

Here's a first draft. Teams say what happened and to whom; the service decides which channels, what text, and whether the user allowed it.

```proto
syntax = "proto3";

package notifications.v1;

import "google/protobuf/timestamp.proto";

// One request = one notification to one user.
// Publish with the Kafka message key set to user_id.
message NotificationRequest {
  // Same value across retries, e.g. "orders:8812:shipped".
  // The service sends at most once per key.
  string idempotency_key = 1;

  // A registered type, e.g. "orders.shipped". The registry fixes its
  // category (security / transactional / marketing), allowed channels
  // and templates. Senders can't override these.
  string notification_type = 2;

  // Recipient. Contact details and preferences are looked up by the service.
  string user_id = 3;

  // Template values, e.g. {"order_id": "8812", "carrier": "UPS"}.
  map<string, string> data = 4;

  // Optional subset of the type's allowed channels. Empty = service picks.
  repeated Channel channels = 5;

  // Optional. Drop it if it hasn't gone out by then.
  google.protobuf.Timestamp expires_at = 6;

  // When the event happened in the sender's system.
  google.protobuf.Timestamp occurred_at = 7;
}

enum Channel {
  CHANNEL_UNSPECIFIED = 0;
  CHANNEL_PUSH = 1;
  CHANNEL_SMS = 2;
  CHANNEL_EMAIL = 3;
}
```

For a team, switching over means registering a type and its templates once, then publishing a user ID, a type, a key and a few data fields.

**Why there's no category field.** If each request said "marketing" or "transactional", the promotions opt-out would only work while every team labels correctly, and a team chasing a campaign target has a reason to label generously. Putting the category on the registered type means your team reviews it once per type, and it gives you one place to settle grey cases like "your order shipped, here's 10% off your next one". The cost is the registry: a table and a short review before a team can send a new type. If that's too much friction, a category field in the request is the fallback, but then opt-out depends on every team getting it right.

**The idempotency key fixes some of your duplicates, not all.** Kafka redelivers after a consumer crash, and FCM, Twilio and SES won't dedupe for you, so the service records each key as sent and checks before sending. A small window remains where the provider accepted the message but the record wasn't written yet. But if today's duplicates come from two teams both sending "payment failed" for the same event, a key won't catch it, because each team picks its own key. That needs one owner per type. Do you know which kind you're seeing?

Migration can recreate the same complaint: if a team turns on the new path before removing its old code, users get both. Move one type at a time and switch off the old sender in the same release.

**expires_at** exists because a backlog produces wrong messages: a promotion that ended Friday arriving Saturday, or "shipped" arriving after "delivered".

**Contact details stay out of the request** so there's one official copy. Which system owns email, phone and preferences: your Postgres, or an account service? If the account service, you'll either call it at send time or keep a synced copy, and need to decide which wins when they disagree.

**One change to the plan, not the schema.** A promotion to all 5M users is 5M requests. On one topic, a "password changed" notice published just after the campaign waits behind all of them, and with Twilio and SES rate limits that wait could be hours. I'd split topics (security / transactional / marketing, or at least marketing on its own) with separate consumers, so a campaign can never delay a security notice. Same schema on each. How big do campaigns get, and how fast must they go out? That sets the marketing path's capacity.

**Two smaller points.**

- Give each team its own Kafka credentials, and have the registry record which service may send which type. Otherwise one buggy or compromised service can text all 5M users from your number. A per-type rate limit helps too.
- `data` will tempt teams to include addresses or order contents, which then sit in Kafka for the retention period. Ask for IDs and only what the template shows.

Last: does a sending team need to know whether its notification was delivered? If so, that's a separate status topic keyed by `idempotency_key`; this schema doesn't change.
