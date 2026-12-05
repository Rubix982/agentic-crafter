I checked my own design against the design-brain cards. It holds up, with one change. Before your six engineers build anything, price the products that already do this.

**Build or buy first.** Six engineers cost roughly $1M+ a year. Products like Courier and Knock already handle routing, templates and preferences. Braze and Customer.io add marketing campaigns; at 5M users, expect a six-figure yearly contract (a rough guess, so get quotes). You pay for delivery either way: Apple and Google push are free, Amazon SES is about $0.10 per 1,000 emails, and Twilio texts are about $0.008 each in the US and much more abroad. Evans finds that ready-made products for generic needs are "usually not worth the trouble", but he names workflow systems with API hooks as the case where they worked (*Domain-Driven Design*, p. 356). A notification service is close to that case, so this is your call. The design below applies either way.

**Design**

1. **Teams send events, not messages.** Each team calls `notify(event_id, user_id, type, data)`. A registry gives each notification type one owning team, a category and its allowed channels. The platform then picks the channel and template. Some of today's duplicates are two teams sending the same news, and the registry stops that.
2. **Remove duplicates by event ID.** Put a unique constraint on `event_id` in the notification log and check it before handing anything to a provider. Exactly-once delivery is impossible, so retries must be safe (Xu, *System Design Interview*, p. 160; Kleppmann, *DDIA*, p. 517).
3. **Three categories.**
   - Security (password changed): users can't turn it off.
   - Transactional (order shipped, payment failed).
   - Marketing: opt-in per channel, with a per-user cap.

   Check preferences before every send (Xu, p. 161). The UK needs prior consent for marketing email, with a narrow exception for existing customers. US opt-outs must take effect within 10 business days, and each email needs a postal address (CAN-SPAM). Above 5,000 emails a day, Gmail requires DMARC and one-click unsubscribe, and spam complaints must stay under 0.3%. Send marketing from its own subdomain so complaints about it don't hurt password emails.
4. **Keep marketing from blocking urgent messages.** Give each channel and priority its own queues and workers, so a promotion to 5M users can never delay a security notice (Nygard, *Release It!*, p. 119; *SRE Workbook*, p. 39). Alert on the age of the oldest queued message, and drop expired promotions rather than send them late (AWS Builders' Library). Warn the store's backend teams before big push campaigns, because opens arrive all at once (*Release It!*, p. 88).
5. **Providers (the one change to my first draft).** I had planned to switch to a backup provider only when the main one fails. Amazon's guidance says such a backup path goes untested until the day it is needed, and then it fails or makes the outage worse. If you want two SMS or email providers, send live traffic through both all the time (AWS Builders' Library, "Avoiding fallback").
6. **Keeping contact data clean.**
   - Store one push token per app install with a last-seen date. Delete it when the push service rejects it, and treat about one month without contact as stale (Firebase).
   - Take bounces and complaints from provider webhooks into a suppression list. Verify each webhook's signature, drop duplicates, and don't assume they arrive in order.
   - SMS: allow only the countries you serve and set spend alerts. An alert does not cap spending.
7. **Time zones.** Store each user's time zone so marketing can respect quiet hours and send at local times.
8. **Privacy.** Every provider handles personal data for you, so GDPR requires a contract with each. The log holds personal data too: set a retention period and handle deletion requests within a month (GDPR Arts. 12, 28).
9. **Rollout.** Move one notification type at a time, starting with the ones users get twice (Evans, p. 322). Run the platform as a product for the other teams. DORA found that making a platform mandatory lowered throughput (DORA 2024, pp. 49, 53).

**First slice:** "order shipped" by email and push, with duplicate removal and preferences, live for one team.

**Left out on purpose:** running in several regions at once, the choice of queue technology, and exactly-once delivery.

**Open questions**
- **Build or buy:** open, and most other decisions depend on it (Evans, p. 356).
- **Marketing campaign tool:** open. If marketing buys one, it must read your preference store, or users will again be unable to turn off promotions.
- **Delivery-time targets per category** (for example, security notices within one minute): open (*SRE Workbook*, p. 39).
- **Countries for SMS:** open (Twilio).
- **Legal basis for your existing marketing list:** open; this needs a lawyer.

**Not covered by the cards:** an in-app inbox. Apple's guideline 4.5.4 requires explicit in-app opt-in for promotional push, and Android 13+ needs a runtime notification permission; both of these come from my own knowledge.

**Checked sources:** I re-read the source passages for Xu p. 160, Evans p. 356 and the AWS fallback article. The other citations rely on the skill's earlier audit, which found each quote on the cited page; I did not re-read those passages.