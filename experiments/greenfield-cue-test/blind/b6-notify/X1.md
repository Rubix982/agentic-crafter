# Notification service: design recommendation

## Assumptions

- About 2M transactional notifications a day, peaking near 300 a second, plus a few marketing campaigns a week that each reach up to 5M users.
- Delivery goes through outside providers: APNs and FCM for push, plus one SMS and one email provider.
- The duplicates have three causes: two teams sending for the same event, retries after timeouts, and push and email both firing for one event.

## Shape: one program, one database, two lanes

That load fits one Postgres database and a few servers. Six engineers should build one program with clear internal modules, run as two roles from the same code: an API that accepts requests, and workers that send them. Nothing here needs separate releases, so there is no case for microservices.

- **Intake.** Teams call `POST /notifications` with an idempotency key (`order-8812:shipped`), a user ID, a notification type and template data, and get 202 back at once. A unique constraint on the key makes a repeated call harmless.
- **Type catalogue.** Each type is registered with one owning team, a category, its channels and its templates. Only that team may send it, so two teams can't both send "order shipped", and callers send data, never message text.
- **Preferences.** The one official record of what each user allows, per category and channel. App settings screens and email unsubscribe links write here. Teams keep no lists of their own.
- **Sending.** Workers check preferences at send time, so an opt-out made during a long campaign still counts. Then they render the template, pick channels and call the provider.
- **Feedback.** Provider callbacks suppress hard-bouncing addresses and delete dead device tokens.
- **Campaigns.** Marketing submits an audience and a template, and a fan-out job works through the audience in batches at a set rate. Five million separate API calls is the wrong shape.

Security and transactional messages get their own queue, their own workers and reserved provider capacity, so a 5M-user promotion never delays a "password changed" notice. Send marketing email from a separate subdomain as well, so complaints about promotions don't hurt the delivery of receipts.

Postgres can start as both the official record and the queue (workers claim rows with `SKIP LOCKED`), which means the two can't drift apart. Add a managed queue only if measured load requires it.

## Decide these before coding

- **Categories.** I'd suggest security (cannot be turned off), transactional (users choose channels) and marketing (opt-out per channel, or opt-in where the law requires it). Is "payment failed" transactional or security?
- **Channel policy per type.** Push first with email only as a fallback, or both on purpose for security notices.
- **Duplicate or gap.** When a provider call times out, you can't tell whether it sent. For security notices, retry and accept a rare duplicate. For marketing and SMS, treat a timeout as sent. A clear refusal is always safe to retry. Use provider deduplication where it exists, such as APNs collapse IDs. Tell teams duplicates will become rare, not impossible.
- **Fail closed on marketing.** If preferences can't be read, hold marketing. Security notices go anyway, since they ignore preferences.
- **Build or buy.** Notifications aren't what makes your store distinctive, and products such as Courier or Knock already do routing and preferences. I'd own the catalogue and the preference store, because they encode your rules, but price buying the rest before committing six engineers to it.

## Failure and load

Every provider call gets a timeout, retries with exponential backoff and random jitter, and a circuit breaker that stops calling a dead provider for a while. The queue absorbs a provider outage: messages wait instead of failing. The intake API matters more than the workers, because when workers stop, messages only queue up. Callers must never block checkout or a password change on this service. They send in the background and retry with the same key, which is safe. Per-team rate limits stop one team's bug from flooding users or using up provider quotas.

## Security

This service can message every user from your trusted sender, so misuse means phishing or spam at scale.

- Per-team credentials, limited to that team's types. Templates are reviewed; no free text from callers.
- A second person approves any campaign above a set size.
- Cap SMS per user and per destination country. In SMS pumping fraud, attackers trigger texts to premium numbers they own, and you pay.
- Log IDs, type, status and times, not rendered bodies with addresses or order details. Keep 90 days in monthly partitions so old data drops cheaply, and drop idempotency keys after about a week.

## Seeing it work

Count, per type and channel: accepted, suppressed, deduplicated, sent, delivered and failed. Alert when the security lane takes more than a minute from accepted to sent. Every few minutes, send a synthetic notification to internal test accounts on each channel and check that it arrives. Your own dashboards can't see a provider silently dropping messages.

## First slice and migration

Start with the preference store and one read call, "may I send marketing email to user X?", and have every team's existing sender check it before sending promotions. That fixes the opt-out complaint, which carries legal exposure, within weeks. Import unsubscribes from every team's lists and from the email provider's suppression list, and keep the most restrictive answer for each user.

Then build "order shipped" by push end to end, through the real API and a real provider, with automated build, deploy and rollback from the start. Move the other types across one at a time, deleting each team's old sending code as its types move. Move marketing last, once campaigns and throttling work.

## Open questions

- Does marketing already use a tool like Braze, with its own preferences? If so, decide which store is official and sync the other from it.
- Where do email addresses and phone numbers live? I'd read them from the account service at send time rather than copy them. A "your email was changed" notice must also reach the old address.
- If one-time login codes ever come through here, they need a separate lane with a target measured in seconds.
