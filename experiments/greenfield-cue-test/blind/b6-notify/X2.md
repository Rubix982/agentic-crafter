# Notification service: design recommendation

## Recommendation

Build one service, owned by the platform team, with one Postgres database. Buy delivery: APNs/FCM for push, an SMS provider, an email provider. What you build is the middle part the complaints are about: one official record of what each user agreed to receive, and an intake API that will not send the same notification twice. Fix the promotions opt-out first, then migrate one notification type at a time.

## Assumptions

- A few million messages a day, peaks of a few hundred per second, plus campaigns to the whole user base spread over hours. One Postgres and a few worker processes carry that.
- Campaign authoring and audience selection stay in marketing's current tool; this service delivers and enforces consent.
- An account service owns email addresses and phone numbers; this service owns device tokens.
- US and EU users, so CAN-SPAM, TCPA (SMS) and GDPR apply.

## What to build

One codebase, deployed as an API process and worker processes.

**Type catalog, in git.** Each type (`order_shipped`, `password_changed`, `spring_sale`) declares a category (security, transactional, marketing), allowed channels, priority, owning team and templates. Teams add types by pull request. Category sets the rules: security messages cannot be turned off; marketing needs consent and honours every opt-out.

**Intake API.** `POST /notifications {type, user_id, idempotency_key, data}` returns 202. Callers send facts, never content or addresses. A unique constraint on (type, idempotency_key) means retries, or two services sending `order_shipped` for order 123, produce one message. A batch endpoint takes a campaign id and a list of users.

**Preference store.** Per user, per category and channel, plus SMS consent with timestamp and source. Checked at send time, not at intake, so an unsubscribe at 10:00 stops a send queued at 09:00. Fed by the app settings screen, one-click unsubscribe in emails (Gmail and Yahoo now require it for bulk senders), and STOP replies from the SMS provider.

**Queues by priority.** Security and transactional never wait behind a campaign; under overload or a slow provider, marketing pauses first. A Postgres table read with `SKIP LOCKED` is enough at these rates and keeps request, dedup record and job in one transaction. If campaign fan-out starts slowing transactional sends, move to a managed queue; that is the choice most likely to need reversing.

**Delivery log.** Each attempt with provider status from callbacks, partitioned by day and dropped after 30–90 days. Store template id and variables rather than rendered bodies, and never log links from security messages.

## Find out which duplicates you have

Classify 50 complaints before building. Caller retries are fixed by the idempotency key. Two teams sending the same event are fixed by one type with one owner. The same event on push and email needs a channel policy (push, fall back to email when no device), not every channel at once. The migration will create a fourth kind unless the old code for each type is switched off the day the new path goes live.

Delivery to a provider cannot be exactly-once: after a timeout you don't know if the message went. Retry security and transactional messages, since a rare duplicate beats a missing "payment failed". Don't retry marketing after an ambiguous timeout.

## Failure and monitoring

Callers need only intake to be up; delivery can lag. Make intake the highly available part, and have callers retry with the same key, which the dedup makes safe. Put timeouts and circuit breakers on each provider. A second email provider for security messages can wait.

From outside, watch per type the share delivered within target (say, password changed within one minute), bounce and complaint rates, and a canary account that receives each type on each channel hourly.

## Security

Two attacks matter. SMS pumping: bots trigger texts to premium-rate numbers and you pay, so rate-limit SMS per user, number and country. And a compromised internal service phishing 5 million users: limited because callers can send only registered types with reviewed templates, and each caller identity is allowed specific types. Require a second approval for sends over, say, 100,000 users. If the permission check cannot run, refuse.

Send "password changed" and "email changed" to the previous address too, or an attacker who took the account is the only one told.

## First slices

1. Before any pipeline: build the preference store and unsubscribe flow, import every existing opt-out from team databases and provider suppression lists (most restrictive wins), and make each current marketing sender check it. This fixes the opt-out complaint, your main legal exposure, in weeks.
2. Thinnest real slice: `order_shipped` by push through the real API, queue and provider, for 1% of users, with the old sender off for them. Automated deploy and rollback from day one; tests drive the public API against a fake provider.
3. Migrate one type at a time, marketing last since it is the heaviest load. This first version is meant to be kept and grown.

## Decide or watch

- **Buy or build the middle.** Knock, Courier, Braze and open-source Novu cover much of this. Spend a week evaluating; build if per-message pricing at your volume or tight coupling to your user model rules them out.
- **Who decides a type's category.** Teams will label promotions "transactional" to dodge opt-outs. The platform team needs a veto.
- **SMS scope.** It is the costly, legally strict channel; default it to security messages.
- **Quiet hours and frequency caps** are changeable policy, so config, not code. Not v1.
- **Open question:** if marketing's tool keeps sending directly, it must read this preference store.
