I'd start by deciding whether to buy before you build anything. After that, the two complaints come down to one place that removes duplicates and one consent check that every message must pass.

## 1. Build or buy
Routing notifications is a problem every business has; it doesn't set your store apart.
- **Buy a full product:** Braze, Iterable or Customer.io cover campaigns and order messages, priced per active user. At 5 million users expect low-to-mid six figures (USD) a year; get quotes.
- **Buy a routing layer:** Knock or Courier, or self-host the open-source Novu, in front of your own push, email and SMS providers. Much cheaper.

Evans warns that bought parts are "usually not worth the trouble" (DDD, pdf p. 356). The counter-argument is that notifications aren't your core business. I'd lean towards buying the marketing tool and building a thin service for order and account messages. Either way, keep **one** preference store and **one** place that removes duplicates.

## 2. Design (if you build)
1. **Teams send events, not messages.** For example: `order_shipped`, user, idempotency key, details. A catalogue gives each message type one owning team, a class, its channels and a template. Many of today's duplicates are probably two teams sending the same thing.
2. **Remove duplicates.** Derive the key from the business event (order ID + type) and enforce it with a unique constraint in a notification log. Check again before each provider call, because a retry repeats the outside effect (Kleppmann, DDIA, p. 517). Exactly-once delivery is impossible; aim for "rarely twice, never lost" (Xu, System Design Interview, p. 160).
3. **Three classes with separate queues.** Security (password changed, which users cannot turn off), transactional, and marketing. Give each class and channel its own workers, so a 5-million-user promotion can't delay a security alert (SRE Workbook, p. 39; Release It!, p. 119). Alert on the age of the oldest queued message and use dead-letter queues (AWS Builders' Library, "Avoiding insurmountable queue backlogs"). Spread promotional sends over time so the wave of clicks doesn't take the store down (Release It!, p. 88).
4. **Consent.** Store preferences per category and channel and check them at send time. Feed one suppression list from unsubscribes, hard bounces and complaints. UK marketing email needs prior consent, with only a narrow exception for existing customers. In the US, opt-outs must take effect within 10 business days (CAN-SPAM, §7704). Gmail requires DMARC, one-click unsubscribe and a spam rate under 0.3% above 5,000 messages a day. Send marketing from its own subdomain.
5. **Providers.** Put APNs, FCM, an email provider and an SMS provider behind adapters, with a timeout on every call (Release It!, p. 46). Don't keep a standby provider that only runs during outages; Amazon avoids such fallbacks. If you want two, split live traffic between them (Builders' Library, "Avoiding fallback"). Release It! is more open to designed fallback modes, so this is your call.
6. **Push tokens.** Store one row per app install with a last-seen time. Delete it when FCM reports it as unregistered, and clean up stale ones daily (Firebase).
7. **Provider callbacks** (bounces, delivery receipts). Verify signatures, ignore repeats, and don't assume events arrive in order (Stripe's webhook guidance).
8. **SMS.** Send only to verified numbers on file. Use a country allow-list and limits per number, plus a spend alert. Budgets alert but don't cap (Twilio; Google Cloud and AWS billing docs).
9. **Limits.** Cap messages per user and observe quiet hours in each user's own time zone. Give each team a quota and per-team usage figures (Azure, "Noisy Neighbor").
10. **Logs and privacy.** Log template IDs and their parameters, never reset links or tokens (OWASP Logging). Sign a data processing contract with each provider. Deletion requests must reach the notification log within a month (GDPR, Arts. 12, 28).

## 3. Rollout
- Move one message type at a time. Switch each type's sender in a single step so the old and new code never both send (Evans, pdf p. 322).
- Start with promotions: they cause both complaints and carry the legal risk.
- Make the platform worth adopting. DORA found 6% lower throughput where teams were forced to use a platform for everything (2024 report, p. 53). Make only marketing's consent check mandatory.

## Open questions
- **Buy or build:** still open; it decides most of the work above (Evans).
- **Which countries you serve:** open; it decides the consent rules (CAN-SPAM, UK rules).
- **Two providers per channel:** open; the two books above disagree.
- **Marketing by text message:** open; not covered by my sources.
- **An in-app inbox:** open.

**Skipped on purpose:** surviving the loss of a whole region, and a detailed comparison of queue products. These aren't needed yet for this load.

**Not covered:** US consent rules for marketing texts (TCPA), and EU rules for marketing push messages.

**What the sources rest on:** I re-read the passages for the fallback, DORA, notification-system and CAN-SPAM points in the sources themselves. The other citations rely on checks recorded when the material was last audited.