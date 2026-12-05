**My main advice: buy before you build.** Physio practice software such as Jane or Cliniko already handles online booking, front-desk booking, text reminders and no-show fees charged to a saved card. For 14 therapists I'd expect a few hundred to about $1,000 a month plus per-text fees, but check current quotes. Three months of a part-time contractor, plus years of upkeep, probably costs more. It also leaves you relying on custom software built by an outsider, and one study found weaker software teams were more likely to be in that position (Forsgren et al., *Accelerate*, p. 88). Booking isn't what makes your clinics different. One book disagrees: Evans says ready-made parts are "usually not worth the trouble" (*Domain-Driven Design*, p. 356). He means pieces inside a custom system, though, not a whole standard product. It's your decision.

**If you build anyway:**

- **Keep it small.** One web app, one managed PostgreSQL database, one host. At 2,500 patients you don't need extra caches, queues or separate services.
- **Stop double bookings in the database.** The front desk and a patient can grab the same slot at the same moment. Each checks the slot is free, both see "free", and both save. Postgres's default settings don't catch this (Kleppmann, *Designing Data-Intensive Applications*, p. 247). Add a database rule that forbids overlapping appointments for the same therapist.
- **Store times correctly.** Save each appointment as clinic local time plus the clinic's time zone, not only as UTC (Skeet, 2019). Work out the 24-hour cutoff and the "day before" reminder in that zone.
- **Leave Google Calendar one clinic at a time.** Don't build two-way sync with it. Replacing everything at once is "too much to take on at once" (Evans, p. 322). Move one clinic's future appointments over once, then give therapists a read-only calendar feed for their phones.
- **Card on file.** Collect cards with Stripe's own card fields, so card numbers never touch your servers. That keeps your yearly card-security paperwork to the shortest form (Stripe's PCI guide). Show the no-show policy and get agreement when the card is saved.
- **Charging the fee.** Have the front desk mark the no-show, then charge automatically. Use the appointment ID as Stripe's duplicate-protection key so a retry can't charge twice. Expect some charges to fail and show those in a follow-up list. Verify Stripe's incoming notifications are genuine and ignore repeats (Stripe docs).
- **Keep a change history.** Record who booked or cancelled what, and exactly when. That's your evidence when a patient disputes the $40 (Kleppmann, p. 461). Store the 24 hours and $40 as settings, not in the code (Hunt & Thomas, *The Pragmatic Programmer*, p. 203).
- **Reminders.** Run a daily job that marks each appointment as reminded, so a repeated run sends nothing twice. Alert if the job didn't run, and don't schedule it on the hour (Kubernetes CronJob docs). Leave clinical details out of the text and honour STOP replies.
- **Sign-in.**
  - Patients get an emailed sign-in link that is random, works once and expires quickly (OWASP).
  - Avoid texted login codes. Any form that sends texts invites fraud that runs up your SMS bill (Twilio).
  - Staff use a second factor from an authenticator app (Dotson, *Practical Cloud Security*, pp. 29–30).
  - On every request, the server checks that the patient owns that appointment (OWASP).
- **Ownership.** Hold the code, hosting, Stripe and Twilio accounts in your own name, and require automated acceptance tests from the contractor (Evans, p. 356).
- **First release.** Pick one clinic: patients book and cancel, the front desk books, therapists block time off. Add reminders next, then fees. Spend a day at the front desk first, because weekly appointment series, visit lengths and therapists who work at two clinics usually come up there (Hunt & Thomas, p. 204).

**Open questions**
1. Build or buy: still open, and everything else depends on it.
2. Does cancelling less than 24 hours ahead also cost $40, or only not turning up? Open. It decides the fee rules and what patients see when they cancel.
3. Which country, and so which health-privacy law? Open. It decides hosting and the contracts you need with suppliers (in the US, a HIPAA agreement with each one).
4. Weekly appointment series: open. They affect booking, cancelling and reminders.

**Skipped on purpose:** handling large scale, extra caches, multiple regions, gradual rollouts, separate services, and EU privacy law (unless you have EU patients).

**Not covered by the reference cards:** health-privacy law, US registration and consent rules for business texting, and handling card disputes.

I read the passages behind the double-booking, calendar move-over and outside-build points directly in the books. For the Stripe, time-zone and scheduled-job points I relied on an earlier recorded check of those sources, not a fresh reading.