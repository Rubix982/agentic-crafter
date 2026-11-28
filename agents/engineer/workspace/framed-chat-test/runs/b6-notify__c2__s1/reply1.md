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
