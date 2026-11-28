# Notification platform: design recommendation

## The core idea

Build one notification service that teams call with *what happened*. The service then decides whether to tell the user, on which channel, and with what wording:

```
POST /notifications
{ "type": "order_shipped", "user_id": "u_123",
  "idempotency_key": "order_shipped:ord_987",
  "data": { "order_id": "ord_987", "eta": "2026-12-02" } }
```

Teams no longer pick channels, write email HTML, or check opt-outs. Both of today's complaints come from each team making those choices separately, so the service takes the choices over.

## Components

1. **Type catalog.** Each notification type is registered once, through code review, with its owning team, category, default channels, templates and data schema. The API rejects unregistered types. If two teams send "order shipped" today, registering it forces one owner.

2. **Categories.** These are fixed in the catalog and never sent per request, because otherwise promotions start arriving labelled "transactional".
   - *Security* (password changed, new login): always sent, email at minimum, cannot be disabled.
   - *Transactional* (shipped, payment failed): on by default; users may mute individual channels.
   - *Marketing*: per-channel opt-out, recorded consent where the law requires it, quiet hours, frequency caps.

3. **Preference store**, per user, category and channel. It has to absorb every route by which a user opts out: the settings screen, one-click email unsubscribe (Gmail and Yahoo require List-Unsubscribe headers from bulk senders), SMS STOP replies, and push permission revoked at the OS level. Own this store in-house, whatever else you buy.

4. **Pipeline.** The API checks the idempotency key, writes to a durable queue and returns 202. Workers load preferences and contact details at send time, so an email address changed a minute ago is respected. They choose channels, render the template, and enqueue one job per channel. Channel senders call APNs/FCM for push, an email provider (SES, SendGrid) and an SMS provider (Twilio or similar). Keep separate queues for security/transactional and for marketing, so a 5-million-user promotion never delays a password-changed email.

5. **Delivery log.** Record each decision and outcome: suppressed (with the reason), sent, delivered, bounced, failed. Consume provider webhooks to drop dead push tokens and hard-bounced addresses, and to suppress anyone who marked you as spam. Customer support will want a view of this to answer "did I get the email?", so build it early.

## Duplicates have two causes

- **The system sends one event twice** (retries, two teams sending the same thing, replayed events). The required idempotency key, kept for a few days and checked at the API and again before each channel send, makes at-least-once queues behave as once per key and channel. A provider timeout after the provider actually sent can still produce a rare duplicate. That is acceptable.
- **One event goes out on two channels** (push and email both saying "shipped"). This is a policy question rather than a bug. I'd default to one primary channel per type with a fallback: push if the user has a valid token and notifications enabled, otherwise email. Security messages always go by email as well.

Open question: which of these two are users actually complaining about? Check the complaint data before setting the channel policy.

## Marketing

A campaign is 5 million sends, scheduled by time zone and often A/B tested, so give marketing a campaign path instead of 5 million API calls: they submit an audience and a type, and the service fans out at a controlled rate. At this scale the real limits are provider quotas and sender reputation, not your own throughput. Send marketing email from a separate subdomain so a spam-complaint spike after a promotion does not hurt password-reset delivery.

## Build vs buy

Decide this first. Braze, Iterable and Customer.io cover marketing well; Knock and Courier cover transactional orchestration. For six engineers I'd build the catalog, API, preference store and delivery log, use providers for actual delivery, and seriously consider buying the marketing campaign tool, as long as it reads opt-outs from your preference store and does not keep its own. Two preference stores that disagree would recreate the current problem.

## Rollout

Start with one type end to end. password_changed is a good first one: simple, important, and owned by one team. Then migrate team by team. The main risk is old and new paths both sending during migration, which would make duplicates worse for a while. Switch each type behind a flag that turns the old path off in the same change, then delete the old sending code. Track "types still on legacy paths" as the migration measure.

## Decisions you need to make

- Build vs buy, especially for marketing.
- Whether users can turn off transactional notifications on a given channel.
- The default channel for each type, and what SMS is used for. It is the costly channel; I'd limit it to security messages and explicit opt-in.
- Which team owns each existing notification type.

## Assumptions and open questions

- I assumed you are subject to GDPR and US rules (TCPA for SMS, CAN-SPAM for email). Legal should confirm the consent and record-keeping requirements, especially for SMS.
- I assumed device tokens move to the notification service: the apps register them at login and remove them at logout.
- Is an in-app inbox likely to be requested? It is easier to allow for now than to add later.
- How many languages do you support, and who writes the translated templates?
- Existing provider contracts may constrain the choice of email and SMS providers.
