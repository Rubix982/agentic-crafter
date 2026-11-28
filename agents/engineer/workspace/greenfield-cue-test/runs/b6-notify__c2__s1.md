# Notification service: design recommendation

## Assumptions

- Transactional traffic is a few million messages a day. Peak load comes from marketing campaigns that may reach all 5M users within a few hours.
- You keep your hosted providers (an email service, an SMS provider, APNs, FCM). This project does not build delivery infrastructure.
- SMS is not used for login codes. If it is, latency and SMS fraud become central concerns.
- Every team identifies a user by the same user ID. Check this first.

## What to build

Sending through a provider is the easy part. The two complaints come from two things missing today: one record of what each user agreed to receive, and one owner for each kind of message. The service owns:

1. **A catalog of notification types** (`order.shipped`, `payment.failed`, `account.password_changed`, `promo.*`), each with one owning team, a category, default channels and templates. It lives in git and changes are reviewed like code.
2. **The preference store**, per user, per category, per channel, including when and how each consent was given. This is the official copy. App settings screens and email unsubscribe links write to it, and anything else that sends marketing, including a vendor tool, must check it. The security category cannot be turned off.
3. **Device tokens**, registered by the apps. Email and phone stay with the account service and are looked up at send time.
4. **A send log**, keyed by idempotency key.

## Shape

One codebase run as two processes (API and workers), one Postgres database, and a managed queue split into three priorities: security, transactional, marketing. It ships separately from the producers because many teams depend on it. Six engineers have no reason to split it further.

A producer calls `POST /notifications` with type, user ID, data and an idempotency key. The service checks that the caller owns that type, inserts a row with a unique constraint on (type, key), enqueues it, and returns 202 once the row is committed. A repeat call with the same key returns the original result and sends nothing. A worker then checks preferences, renders the template, calls the provider and records the outcome.

The key must come from the business event (`order-8812-shipped`). A random key per call does not catch retries. Preferences are checked at send time rather than at queue time, because a campaign can sit in the queue for hours after someone opts out.

Postgres alone could serve as the queue at this volume. The separate priority queues are there so a 5M-user campaign cannot delay a password-change email.

## Rules that must never break

- **No marketing after opt-out.** This is a legal requirement (CAN-SPAM, GDPR, TCPA for SMS). When importing the opt-out lists that teams and email providers hold today, opted out anywhere means opted out.
- **Security notices always go out.** "Password changed" also goes to the previous email address. The producer must pass that address, because by send time the account holds the new one.

Duplicates can be fixed afterwards, but they should be rare. When a provider call times out you cannot know whether it was sent. Retry email and push. For SMS, where a duplicate costs money, consider not retrying an ambiguous timeout.

## Failure and overload

- Every provider call has a timeout and capped retries with backoff, then goes to a dead-letter queue.
- Under load, pause the marketing queue first.
- Send marketing and transactional email from separate domains, so spam complaints about promotions do not push password emails into spam folders.
- Act on provider feedback. Bounces and complaints add to suppression, and invalid device tokens are deleted. Otherwise they pile up and hurt sender reputation.
- If this service is down, placing an order must not fail. Producers retry later with the same key.

## Data

The send log is what keeps growing, likely tens of millions of rows a month. Partition it by month, keep 90 days, and drop older partitions. Store the template ID and data rather than the rendered text, so less personal data sits around. Preferences and consent history are the data you cannot lose; use point-in-time backups.

## Security

Attackers would want to send phishing through a sender your users trust, run SMS toll fraud, or harvest contact details.

- Only internal services can call the API, and each producer's credential can send only the types it owns.
- Content comes from reviewed templates. Producers fill in fields; they cannot send free text or arbitrary links.
- A campaign above some audience size needs a second person to approve it.
- SMS is rate-limited per user and per destination country.
- Unsubscribe links carry a signed token for one user and one category.

## Seeing that it works

For each type, track accepted, sent, failed, suppressed, and time from accept to send, and alert on the security category's send time. A test account per channel receives a real `order.shipped` every few minutes, so broken delivery shows up from outside.

## Build order

1. Preference store, settings screen and one-click unsubscribe, with the existing marketing sender checking it before each send. This fixes the promotions complaint before any sending moves.
2. The send API with `order.shipped` on push and email, tested through the real API with fake providers, with automated deploy and rollback from the first release.
3. Move the remaining types one at a time behind a flag, so exactly one system sends each type at any moment. Old and new senders running together would produce the duplicates you are trying to remove.
4. Campaigns last.

## Decide or find out

- **Build or buy.** Knock, Courier, Novu and Braze cover much of this. Compare their cost at 5M users with six engineers' time. You need your own preference store and type catalog either way.
- **Where marketing lives.** If it stays in a vendor tool, opt-outs must sync both ways within minutes, or the promotions complaint comes back.
