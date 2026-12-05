**Short answer:** try two off-the-shelf clinic booking products before you build anything. If you build anyway, keep it to one app and one database, and leave no-show fees for last.

**1. Buy before you build (open; everything else depends on it).** Physio clinic software such as Jane or Cliniko already does booking across several clinics, front-desk booking, time off, text reminders and no-show fees charged to a saved card. My rough guess is a few hundred dollars a month for 14 therapists; check current prices. Building it yourself costs about three months of your contractor's time. After that you own a system that holds health data and takes payments, with nobody on call when it breaks.

Booking software isn't what makes your clinics different. Accelerate's advice to build in-house only covers software that sets a business apart (Forsgren et al., p. 88). Evans says bought parts are "usually not worth the trouble" (DDD, p. 356), but he means pieces inside software you're already writing, not a whole standard product. My advice: try two vendors for a month before you commit to building.

**2. If you build anyway, keep it small.** One web app and one managed Postgres database on a single server. 2,500 patients is tiny (Xu, System Design Interview, p. 43).

- **Google Calendar.** The new app owns the schedule. Google Calendar becomes a read-only copy or is retired. Keeping two calendars in sync both ways lets them drift apart without any error (Kleppmann, DDIA, p. 453). Switch over one clinic at a time (Evans, p. 322).
- **Double bookings.** A patient online and the front desk on the phone can take the same slot at the same moment. Postgres's default settings won't catch this (DDIA, p. 247). Keep appointments and time-off blocks in one table, with a database rule that stops two entries for the same therapist from overlapping (a Postgres exclusion constraint).
- **Times.** Store each appointment as its local time plus your city's time zone. Work out the exact moment from that for reminders and the 24-hour rule, and recalculate it if daylight-saving rules change (Skeet; W3C).
- **Reminders.** Run the job every hour. Record when each reminder was sent so a repeated run can't text twice, and get an alert if the job didn't run at all (Kubernetes CronJob docs). Only text numbers already on patient records, never a number typed into a public form. Allow texts to your country only and set a spending alert, because fraudsters abuse open text forms (Twilio, on SMS pumping fraud).
- **No-show fee.** Save cards using Stripe's own card fields, so card numbers never touch your servers. That keeps you on the simplest yearly card-security form, SAQ A (Stripe PCI guide). Record when each patient accepted the cancellation policy. Have the front desk confirm every no-show before any charge. Give each charge a unique key per appointment so a retry can't charge twice (Stripe). Declined and failed charges come back from Stripe as notifications: check they really come from Stripe and handle each one only once (Stripe webhooks).
- **Sign-in and access.** Patients sign in with an emailed link that is random, single-use, short-lived and stored securely (OWASP). Staff use two-step sign-in (Dotson, p. 29). Each patient can only ever see their own appointments (OWASP). Log who booked, cancelled or charged, but never card details (OWASP).
- **Backups and accessibility.** Keep backups, and actually test restoring one (Adkins et al., p. 208). Meet the WCAG 2.2 AA accessibility standard, including buttons at least 24 pixels square; many of your patients are in pain or older (W3C).

**3. Release order.** Front-desk booking at one clinic, then patient self-booking, then text reminders, then no-show fees (Patton, story maps). If three months gets tight, the fees are what slips.

**Open questions**
- **Buy or build:** open, and everything depends on it.
- **Your country's health-privacy law** (e.g. HIPAA in the US, provincial laws in Canada): open. It decides which hosting and text vendors you can use, what contracts you need with them, and what a reminder text may say.
- **Retire Google Calendar or keep a read-only copy:** open (DDIA, p. 453).
- **No-shows:** open. Who declares one, and what happens with disputes and failed charges?
- **Rooms or equipment:** open. Do these limit bookings as well as therapists' time?

**Left out on purpose:** planning for growth, message queues, splitting into services, uptime targets and staged releases. You're too small to need them (Xu, p. 43; SRE Workbook, p. 86).

**Not covered by the cards:** health-privacy law, consent and opt-out rules for texts (TCPA in the US, CASL in Canada), and whether no-show fees are allowed where you are. Get local advice on these.

**How sure I am:** I re-read the DDIA (p. 247) and Evans (p. 356) passages in the books themselves. The Stripe, Twilio, OWASP and time-zone points rely on earlier recorded checks of those sources (5 Dec 2026), not a fresh read.