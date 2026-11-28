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
