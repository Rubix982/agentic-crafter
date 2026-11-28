# Design-question ledger

_Updated after reply 2_

### Q1 · How many users at launch and in a year, and could one machine carry that?
- Status: decided
- 3 clinics, 14 therapists, ~2,500 active patients: one Django app and one Render Postgres is plenty; open slots computed per request with no caching.
- Source: Xu, System Design Interview, ch. 1 pdf pp. 9, 20–22, 28–30; ch. 3 pdf pp. 42–43, 49–50; Kleppmann, Data-Intensive Applications, ch. 8 p. 311; ch. 1 pp. 17–18 (card "Users and one machine")

### Q2 · Can it all start as one program, or must some part run or ship separately now?
- Status: decided
- One Django app built by one part-time contractor; the only separate pieces are Render cron jobs running the same codebase.
- Source: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90 (card "One program or many")

### Q3 · Which rules must never break, even briefly, and which can be fixed afterwards?
- Status: decided
- Never: a therapist with two overlapping non-cancelled appointments (Postgres exclusion constraint, also covers cross-clinic); an appointment charged twice for a no-show (OneToOne NoShowCharge + Stripe idempotency key). Fixable afterwards: time off clashing with existing bookings (saved, front desk moves the clashes).
- Source: Evans, Domain-Driven Design, ch. 6 pdf pp. 116–124; Kleppmann, Data-Intensive Applications, ch. 7 pp. 231–233, 247–251, 266; ch. 12 pp. 525–527 (card "Never broken")

### Q4 · Which rules would hold even without software, and which are today's changeable policy?
- Status: decided (my default in reply 1; user has not confirmed)
- $40 fee and 24-hour cancellation window are policy, kept in settings rather than code; cancelled_at is stored so the rule can be evaluated.
- Source: Martin, Clean Architecture, ch. 20 pdf pp. 186–189; Hunt & Thomas, Pragmatic Programmer, ch. 7 pp. 203, 208–209 (card "Kinds of rule")

### Q5 · How old can the data a user sees get before it counts as broken?
- Status: decided
- Slots are computed fresh from the database on each request; the exclusion constraint is the final check if two people book the same slot.
- Source: Beyer et al., SRE Workbook, ch. 12 pp. 248, 251–252; ch. 13 p. 284; Kleppmann, Data-Intensive Applications, ch. 5 pp. 161–167; Xu, System Design Interview, ch. 1 pdf pp. 15–16 (card "Staleness")

### Q6 · Does the caller need the answer now, or can the work finish later?
- Status: decided
- Reminder texts and no-show charges run in Render cron jobs, not in web requests, so booking does not depend on Twilio or Stripe being up (except when a patient saves a card).
- Source: Xu, System Design Interview, ch. 1 pdf pp. 25–26; Nygard, Release It!, ch. 5 pp. 141–143; also p. 40 (card "Now or later")

### Q7 · When a call to another system hangs or fails, what happens, and is retrying safe?
- Status: decided
- Stripe charges use idempotency key `noshow-{appointment.id}`; reminders guarded by reminder_sent_at so reruns don't double-text. Handling of a failed charge (status "failed") beyond recording it is not yet decided.
- Source: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519 (card "Slow and failed calls")

### Q8 · Can the front desk book a phoned-in patient who has no card on file?
- Status: open (asked in reply 1)
- Depends on it: whether Patient Stripe fields stay optional; whether the no-show fee can apply to phone bookings.
- Source: none

### Q9 · Are there several appointment lengths/types, or one fixed length?
- Status: decided for now (reply 2: user said assume one length)
- One length in settings.APPOINTMENT_MINUTES; AppointmentType and Appointment.appointment_type can be dropped. Slots sit on a grid from each working block's start; off-grid bookings leave unused gaps. Adding types later changes the slot grid and the booking view.
- Source: none

### Q10 · Where will login and permission checks live, and what if a check cannot run?
- Status: open (patient login method asked in reply 1)
- Depends on it: Patient.user (nullable), auth flow for 2,500 occasional users, how staff vs therapist vs patient permissions are split. The open-slots endpoint (reply 2) returns no patient data, so it can be public regardless.
- Source: Adkins et al., Secure and Reliable Systems, ch. 6 pp. 96–97, 112, 119; ch. 8 pp. 152, 159 (card "Checks")

### Q11 · Must the system keep sensitive or personal data at all, and for how long?
- Status: open (flagged in reply 1)
- Appointment records tied to names/phones are health information. Proposed: reminder text limited to date, time, clinic. Open: whether signed agreements with Render, Twilio, Stripe are required; retention period.
- Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463 (card "Sensitive data")

### Q12 · How are therapists' working hours tied to time zones and DST?
- Status: waved off (reply 2: user turned USE_TZ off, everything stored as naive local time; reply 1 had proposed USE_TZ = True with zoneinfo)
- Depends on it: TIME_ZONE must stay set to the city (it is what makes timezone.now() local on Render's UTC servers); Render cron schedules are UTC, so the reminder job's time is converted by hand and shifts with DST; the 24-hour cancellation rule is off by an hour on DST weekends; a clinic in another time zone would mean migrating every stored time; Stripe/Twilio timestamps arrive in UTC.
- Source: none

### Q13 · Which data and actions would do most harm if someone with access misused them?
- Status: open (not raised yet)
- Marking a no-show triggers a $40 card charge; who may mark it, and is it audited? Also who can read patient records.
- Source: Adkins et al., Secure and Reliable Systems, ch. 2 pp. 25–26; ch. 5 pp. 63–65, 75, 81–85; ch. 9 pp. 211–212 (card "Misused access")

### Q14 · Is this replacing an existing system, all at once or one function at a time?
- Status: open (not raised yet)
- Replaces the shared Google Calendar. Depends on it: importing existing future bookings, whether front desk runs both in parallel for a while.
- Source: Evans, Domain-Driven Design, ch. 14 pdf pp. 296, 322, 325 (card "Replacing a system")

### Q15 · How much saved data could you afford to lose, and how would you recover it?
- Status: open (not raised yet)
- Losing bookings means patients arriving unrecorded; depends on Render Postgres backup / point-in-time recovery plan.
- Source: Kleppmann, Data-Intensive Applications, ch. 5 pp. 154–155, 157–158; Adkins et al., Secure and Reliable Systems, ch. 9 pp. 208–209 (card "Data loss")

### Q16 · How will you see, from outside, that each key feature works in production?
- Status: open (not raised yet)
- Silent failures to watch for: reminder cron not running, Stripe charges failing.
- Source: Nygard, Release It!, ch. 13 pp. 230–232; also pp. 25, 31, 82; Beyer et al., SRE Workbook, ch. 2 pp. 21, 24–25; ch. 5 p. 86; Xu, System Design Interview, ch. 1 pdf p. 26 (card "Seeing it work")

### Q17 · What is the thinnest real feature you can build, deploy and test end to end?
- Status: open (not raised yet)
- Candidate: front desk books an appointment for one therapist from computed slots, deployed on Render.
- Source: Freeman & Pryce, Growing Object-Oriented Software, ch. 4 pp. 31–33, 37; ch. 9 p. 79; Martin, Clean Architecture, ch. 17 pdf p. 165; Evans, Domain-Driven Design, ch. 15 pdf p. 360 (card "Thinnest slice")
