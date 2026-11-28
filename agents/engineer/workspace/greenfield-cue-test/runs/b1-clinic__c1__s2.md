# Recommendation: clinic booking app

## Assumptions

- You're in the US or Canada. Either way, appointment records at a physio clinic are health information, so health-privacy law (HIPAA in the US, PHIPA/PIPEDA in Canada) applies to the app and to every vendor that handles patient data.
- Clinical notes, invoicing and insurance billing stay where they are. This app covers scheduling, reminders and the no-show fee.
- The contractor works about 20 hours a week, roughly 250 hours before launch.

## First decision: buy or build

Before commissioning code, spend a week trialling off-the-shelf clinic software. Products such as Jane and Cliniko already handle multi-location online booking, front-desk booking, SMS reminders, cards on file and no-show fees. Check which will sign the privacy agreement your law requires. A part-time contractor building from scratch in three months will deliver less, and you will own the security, payment edge cases and maintenance for as long as you use it.

Build only if something specific rules them out, such as a workflow they can't handle. The rest of this assumes you build.

## Shape of the system

One web application and a PostgreSQL database, in whatever framework the contractor already knows well (Django, Rails, Laravel, Next.js). A responsive site, no mobile app. A background job runner for reminders and fees. Managed hosting with automated backups, and a restore you have actually tested. Stripe for cards; Twilio or similar for SMS. Confirm each vendor that touches patient data will sign the agreement your privacy law requires.

Put the code repository and the hosting, Stripe and Twilio accounts in the clinic's name, not the contractor's.

### Data model

Clinics; therapists; weekly working hours per therapist per clinic (some may split their week between sites); time-off blocks; appointment types with durations (initial assessments usually run longer than follow-ups); patients; appointments; and an audit log of who booked, moved or cancelled what. Open slots are computed as working hours minus time off minus existing appointments, not stored.

### The app replaces Google Calendar

Two-way sync with Google Calendar invites duplicates, conflicts and lost bookings, so make the app the only place appointments live. If therapists want their day on their phone, give them a read-only calendar feed from the app showing times and initials, not full names.

Importing current future appointments will be messy because event titles are free text. Budget front-desk time to match them to patient records.

### Double booking

A patient online and the front desk on the phone will eventually take the same slot at the same moment. Prevent overlapping appointments in the database itself (in Postgres, an exclusion constraint on therapist and time range), not only in application code.

### Patient login

Use one-time codes by text or email instead of passwords. Match online sign-ups to existing patient records by phone number and date of birth, and give front desk a way to merge duplicates.

### Reminders

Send at a fixed time the day before, with a cancel link. Keep the text to clinic, date and time. Record consent to text at registration and honour STOP replies. In the US, business texting needs 10DLC registration, which can take weeks, so start it in week one.

A day-before reminder often arrives inside the 24-hour window, so a cancellation from it may already be late. The message should say whether the fee applies.

### No-show fee

This carries the most legal and customer-relations risk.

- Save cards through Stripe so card numbers never touch your servers. Front desk should not type cards in for phone patients; text them a secure link instead.
- When a card is saved, show the cancellation policy and record that the patient accepted it, with the date and exact wording. That record is your evidence in a chargeback.
- Don't charge automatically because nobody checked in. Front desk marks the no-show, the charge is queued for a few hours later, and staff can waive it (the patient was in hospital, the therapist ran late).
- Charges made without the patient present sometimes fail or ask for extra authentication. Flag failures to front desk rather than retrying.

## What fits in three months

1. **Weeks 1–5:** staff calendar, time off, patient records, Google Calendar import. Staff switch to the app on a fixed cut-over date and Google Calendar goes read-only. Bugs surface with staff before patients see anything.
2. **Weeks 6–9:** patient self-booking and cancellation, SMS reminders.
3. **Weeks 10–12:** card capture with policy acceptance, no-show marking, staff-triggered charges.

If time runs short, launch without the fee and add it a month later. Shipping the fee a month late does less damage than shipping one that charges the wrong person.

## Decisions for you

1. Buy or build.
2. Does the $40 apply to late cancellations as well as no-shows? Your wording suggests yes. If so, I'd still let patients cancel online inside 24 hours, with a warning that the fee applies, so the slot can be rebooked.
3. Is a card required to book? If phone bookings can skip it, those patients can't be charged.
4. Which appointment types can patients book themselves? Many clinics keep first assessments phone-only.
5. Can patients book any therapist, or only their usual one?
6. How far ahead can people book, and how close to the start?
7. Who maintains it after launch? One part-time contractor is a single point of failure for a system holding health data and taking payments.

## Watch out for

- Staff two-factor login and role-based access from the start.
- Store times in UTC and display local time; daylight-saving changes are a classic source of reminder bugs.
- Child patients: who books for them, and who gets the texts.
