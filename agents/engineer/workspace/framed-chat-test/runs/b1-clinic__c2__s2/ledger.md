# Design ledger — clinic booking app

_Updated after reply 1._

Context: 3 physio clinics in one city, 14 therapists, ~2,500 active patients, one part-time contractor, launch in ~3 months. Stack chosen by user: Django + Postgres on Render, Stripe (saved cards), Twilio (SMS reminders).

Small, low-stakes system. Not needed yet: peak-load estimates, splitting into several programs, overload shedding, degrade order, blast radius, staleness budgets, outside-system translation layers.

---

### Q1 · How many users at launch and in a year, and could one machine carry that?
**Status:** decided
**Decided:** ~2,500 patients, 14 therapists, 3 clinics. One Django app and one Postgres database on Render, made bigger if needed.
Source: Xu, System Design Interview, ch. 1 pdf pp. 9, 20–22, 28–30; ch. 3 pdf pp. 42–43, 49–50; Kleppmann, Data-Intensive Applications, ch. 8 p. 311; ch. 1 pp. 17–18 (card "Users and one machine")

### Q2 · How many teams will build and change this at once?
**Status:** decided
**Decided:** One part-time developer, so one program with no service split.
Source: Martin, Clean Architecture, ch. 15 pdf p. 143; Evans, Domain-Driven Design, ch. 14 pdf p. 339; Hunter, Advanced Microservices, ch. 1 p. 5; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90; Brooks, Mythical Man-Month, ch. 4 pp. 44, 47–50 (card "Teams")

### Q3 · Is the data mostly records linked to each other, or self-contained items loaded whole?
**Status:** decided
**Decided:** Linked records (clinic, therapist, patient, appointment), so relational Postgres fits.
Source: Xu, System Design Interview, ch. 1 pdf p. 8; Kleppmann, Data-Intensive Applications, ch. 2 pp. 34–35, 38–39, 41 (card "Data shape")

### Q4 · Which rules must never break, even briefly, and which can be fixed afterwards?
**Status:** decided
**Decided:** A therapist must never be double-booked. Enforced by a Postgres exclusion constraint on (therapist, [starts_at, ends_at)) ignoring cancelled rows; needs btree_gist. The view catches IntegrityError and shows "slot just taken".
Source: Evans, Domain-Driven Design, ch. 6 pdf pp. 116–124; Kleppmann, Data-Intensive Applications, ch. 7 pp. 231–233, 247–251, 266; ch. 12 pp. 525–527 (card "Never broken")

### Q5 · Which rules would hold even without software, and which are today's changeable policy?
**Status:** decided
**Decided:** The 24-hour cancellation window and the $40 fee are policy, so they go in settings, not code.
Source: Martin, Clean Architecture, ch. 20 pdf pp. 186–189; Hunt & Thomas, Pragmatic Programmer, ch. 7 pp. 203, 208–209 (card "Kinds of rule")

### Q6 · What does "no-show" mean: does a cancellation inside 24h count, who marks it, and what if there is no card on file?
**Status:** open (asked in reply 1)
**Depends on it:** Whether late cancellations are charged, whether charging is automatic or staff-triggered, and how phone-booked patients without a saved card are handled. Affects the fee job and Appointment status handling.
Source: Evans, Domain-Driven Design, ch. 2 pdf p. 48; ch. 14 pdf pp. 295, 299; Hunt & Thomas, Pragmatic Programmer, ch. 7 p. 210 (card "Words")

### Q7 · Are all appointments the same length?
**Status:** open (asked in reply 1)
**Depends on it:** If lengths vary, an AppointmentType model with a duration is needed and slot generation must step by type. Current models store starts_at/ends_at, so they survive either answer.
Source: none

### Q8 · How are time zones and daylight saving handled?
**Status:** decided
**Decided:** One TIME_ZONE for all clinics (same city). Working hours are local wall-clock TimeFields with valid_from/valid_until; appointments and time off are aware datetimes. Slots are built per date with ZoneInfo(TIME_ZONE).
Source: none

### Q9 · What happens to existing appointments when a therapist blocks time off over them?
**Status:** open (suggestion made in reply 1)
**Depends on it:** Suggested: show front desk the overlapping appointments; do not auto-cancel. Not confirmed by user.
Source: none

### Q10 · When a call to Stripe or Twilio hangs or fails, what happens, and is retrying safe?
**Status:** decided at model level; declined-charge handling open
**Decided:** reminder_sent_at stops duplicate texts on a re-run. Stripe charge uses idempotency_key "noshow-{appointment id}" and stores the PaymentIntent ID so a retry cannot double-charge. Still open: what happens when a no-show charge is declined.
Source: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519 (card "Slow and failed calls")

### Q11 · Does the caller need the answer now, or can the work finish later?
**Status:** decided in principle
**Decided:** Reminder texts and no-show charges run as a scheduled job (Render cron), not inside web requests. Job schedule and details not yet designed.
Source: Xu, System Design Interview, ch. 1 pdf pp. 25–26; Nygard, Release It!, ch. 5 pp. 141–143; also p. 40 (card "Now or later")

### Q12 · Must the system keep sensitive or personal data at all, and for how long?
**Status:** decided (retention period open)
**Decided:** Keep names, phone numbers and Stripe customer/PaymentIntent IDs only. No card data, no clinical notes. Reminder SMS limited to time, clinic and therapist. Retention period not discussed.
Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463 (card "Sensitive data")

### Q13 · Is this replacing an existing system, all at once or one function at a time?
**Status:** open (asked in reply 1)
**Depends on it:** Google Calendar cutover: whether future bookings are imported, whether the calendar runs in parallel, and which copy is official during any overlap (if both are used, double-booking protection from Q4 only covers the app's copy).
Source: Evans, Domain-Driven Design, ch. 14 pdf pp. 296, 322, 325 (card "Replacing a system")

### Q14 · Where will login and permission checks live, and what if a check cannot run?
**Status:** open (not yet raised with user)
**Depends on it:** Three roles: patients see and cancel only their own appointments; therapists edit only their own time off; front desk books for any patient. Patient.user is nullable for phone-only patients.
Source: Adkins et al., Secure and Reliable Systems, ch. 6 pp. 96–97, 112, 119; ch. 8 pp. 152, 159 (card "Checks")

### Q15 · How much saved data could you afford to lose, and how would you recover it?
**Status:** open (not yet raised with user)
**Depends on it:** Booking data is the clinics' schedule; needs Render Postgres backups on a plan that includes them. Low effort, raise before launch.
Source: Kleppmann, Data-Intensive Applications, ch. 5 pp. 154–155, 157–158; Adkins et al., Secure and Reliable Systems, ch. 9 pp. 208–209 (card "Data loss")
