# Notification service: recommendation

## Assumptions

- 5M users, maybe 1M active daily. Transactional sends run in the low millions per day: tens per second on average, a few hundred at peak. The real peak is a campaign to everyone: 5M sends, about 1,400 a second if spread over an hour.
- All teams share one user ID, and the account service owns email and phone number.
- One region, mostly one country. One Postgres server carries this load comfortably.

## What I would build

One service, owned by the platform team, shipped as one program with two roles: an API that accepts requests and workers that deliver them. One Postgres database and one durable queue (whatever your company already runs; at this volume a Postgres-backed queue also works). Buy delivery: APNs and FCM for push, one email provider, one SMS provider, each behind a small adapter.

A team's request carries a user ID, a category (`order_shipped`), template data, and an idempotency key built from the business event (`order-8812:shipped`). Callers never pass addresses, phone numbers or message text. That rule is what lets the service fix both complaints, because only it knows who to reach and whether it may.

The API stores the request and returns at once; delivery happens later. A unique constraint on the idempotency key makes a repeat a no-op, so callers can retry safely, and two teams emitting the same event produce one message. Callers should not block on the service either: if it is down, they keep the request (an outbox table in their own database is the usual way) and retry. An order must never fail because a notification could not be queued.

A worker then looks up the category's rules: its class, its channels and their order. It reads the user's preferences and contact points at send time, not when the request was queued, so an opt-out made mid-campaign takes effect. Then it renders the template and calls the provider with a timeout, retrying with backoff and jitter.

## Decisions that matter most

**Categories are registered, not self-declared.** Each category, its class (security, transactional, marketing) and its templates live in a reviewed config repository. If teams label their own messages, a promotion will eventually be labelled transactional to get past opt-outs. Security messages such as "password changed" cannot be turned off; marketing can be turned off per channel.

**This service owns the official preference record.** If marketing keeps an outside campaign tool, that tool reads opt-outs from here or receives them within minutes. Two drifting copies of consent is how people keep getting promotions they turned off.

**Separate lanes by class.** Transactional and marketing get separate queues and worker pools, so a 5M-recipient campaign cannot delay a password-changed notice. Under overload or a provider outage, marketing pauses first and security messages go last.

**Fail closed on marketing.** If the preference read fails, marketing waits. Transactional messages still go.

**Some duplicates will remain.** If a worker crashes after the provider accepts a message but before recording it, the retry sends it again. Pass your key to providers that accept one, and accept the rare duplicate. Also find out what users mean by "twice": a push and an email for the same order may count. Decide per category whether email is a fallback or a second copy.

**Separate email sending identities.** Send marketing from a different subdomain, so spam complaints about promotions don't push password emails into spam folders.

## Security

This service can message 5M people in your brand's name, so a stolen credential becomes a phishing tool. Each calling team gets its own credential, limited to its own categories. Callers send template IDs, never free text. A send to all users needs a second person's approval. Keep message content out of logs and sensitive details off the lock screen.

SMS has its own attack: fraudsters trigger texts to premium-rate numbers they control. Rate-limit per user and per number, and allow only the countries you sell to.

## What piles up

The send log (roughly 100 GB a year if every send is kept) and device tokens. Delete log rows after a fixed period, say 90 days, keeping counts. Remove tokens when APNs or FCM reports them invalid. When an account is deleted, delete its contact points, preferences and log rows.

## Seeing it work

Per category, measure time from request to provider acceptance, failure rate, and sends to opted-out users, which must be zero. Every few minutes, send synthetic notifications to test accounts on each channel and alert when they fail to arrive; a healthy API says nothing about whether email lands. Watch email bounce and complaint rates.

## First slice and migration

Build one category end to end first: "order shipped" by email, called from the real order code, with idempotency key, preference check, send log, automated deploy and rollback. Then add push, then the in-app preference screen together with marketing email, then SMS.

Migrate one category at a time behind a switch that turns the old sender off as the new one goes on. Running both creates exactly the duplicates you are removing. Delete each team's old sending code when its categories have moved.

## Open questions

- **Buy the whole thing?** Vendors such as Braze, Customer.io or Courier already do preferences, templates and multi-channel delivery. With six engineers, price one before committing. The case for building is strongest if you want to own consent rules and cross-team deduplication.
- **One-time login codes?** They need seconds, not minutes, and would need their own lane.
- **SMS cost.** A promotion to 5M users by text costs tens of thousands of dollars. Who approves it?
- **Which consent laws apply** (TCPA, GDPR, CASL)? That decides the default opt-in state for each channel.
