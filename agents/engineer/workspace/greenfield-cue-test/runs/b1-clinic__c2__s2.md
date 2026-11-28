# Design recommendation: clinic booking app

## First, check whether you need to build it

Online booking, therapist time off, front-desk booking, SMS reminders and a no-show fee on a card on file are the standard features of practice-management products built for physio clinics (Jane, Cliniko and similar). They charge a monthly fee per therapist, already deal with health-privacy rules, and could be running in weeks. With a part-time developer and three months, I'd spend the first week trialling two of them against your real workflow. Build only if something your clinics need is missing, and write down what it is. That gap is the part worth paying a developer for.

If you do build, here is how I would do it.

## Size and shape

This is a small system. Fourteen therapists at roughly 10 patients a day is about 150 appointments a day. One web application, one Postgres database, one managed host, and a simple background-job runner. No microservices, no caching. Use whichever framework the contractor knows best, ideally one with built-in login and admin screens (Django, Rails, Laravel), so the front desk gets usable screens early.

## What must never break

1. **No therapist is double-booked.** Enforce it in the database: a Postgres exclusion constraint on (therapist, time range) for active appointments. If two patients click the same slot at once, one fails, whatever bugs sit above.
2. **No patient is charged wrongly.** See payments.
3. **Patient data doesn't leak.** Who attends a physio clinic is health information.

Missed reminders or a short outage are recoverable, because patients can still phone.

## Data

Clinics, therapists, weekly working hours (therapist, clinic, day, hours), time-off blocks, appointment types with durations (initial assessment vs follow-up), patients, and appointments with a status: booked, cancelled, late-cancelled, attended, no-show. Keep a log of reminders sent and charges made. Open slots are working hours minus time off minus appointments; at this size, calculate them on each request.

Store times in UTC. The 24-hour rule crosses daylight-saving changes twice a year. Fee amount, cancellation window and booking horizon are policy, so put them in settings, not code.

## Google Calendar

Make the new app the only place appointments are created. Don't build two-way sync: you would have to decide which copy wins every time they disagree, and that alone could eat the three months. If therapists want to keep seeing their day in Google Calendar, push a one-way, read-only copy. It doubles as something the front desk can read if the app is down.

## Payments

Use Stripe or Square and never handle card numbers yourself. Save the card when the patient books, with the cancellation policy shown on that screen. That recorded consent is what allows a later charge without the patient present. For phone bookings, the front desk texts the patient a link to add a card.

Don't automate the charge. Staff mark an appointment no-show, then press "charge $40". The charge uses an idempotency key tied to the appointment, so a double click or a retry cannot charge twice. Some charges will fail (expired card, bank asks for authentication); list those for follow-up. At your volume that's a few clicks a week, and a person deciding handles genuine emergencies without refunds.

## SMS reminders

A daily job sends tomorrow's reminders through Twilio or similar and records each send, so a rerun doesn't text twice. The message holds the time, clinic and a cancel link, no treatment details. Honour STOP replies. In the US, business texting needs carrier registration (10DLC) that can take weeks, so start it in week one.

## Security and privacy

Assume health-privacy law applies (HIPAA in the US; PIPEDA or provincial law in Canada). Choose a host and SMS provider that will sign the required agreements, and keep clinical notes out of this system.

Patients log in with a one-time code by text or email. Staff use passwords plus two-factor. Four roles: patient, therapist, front desk, admin. Put permission checks in one place on the server, deny by default, and test that a patient can't open someone else's appointment by changing an ID in the URL. The most harmful misuse is a staff account exporting the patient list or issuing charges, so log both.

## Seeing that it works

Error tracking, an uptime check on the booking page, an alert if the reminder job hasn't run by its usual time, and a daily email to you listing bookings, cancellations and charges. Daily backups with point-in-time recovery, and one test restore before launch.

## Order of work

1. **Weeks 1-5, staff side only:** schedules, time off, front-desk booking and cancelling, import of future appointments from Google Calendar. Launch at one clinic, then move the other two. Switch each clinic over completely rather than keeping two calendars.
2. **Weeks 6-7:** SMS reminders.
3. **Weeks 8-11:** patient self-booking and cancelling, with card saving.
4. **Shortly after launch:** the no-show charge button. Three months part-time is tight, and this feature has the most to lose if rushed.

From week one: automated deploys, a staging copy with Stripe in test mode, and tests that go through the real web endpoints. Specifically test two simultaneous bookings of one slot, and the 24-hour rule across a daylight-saving change. Treat this version as the one you keep and grow.

## Open questions (my assumptions in brackets)

- Does cancelling inside 24 hours cost the same $40 as not showing up? (Yes.)
- Who can waive a fee? (Front desk and admin.)
- Can new patients book online, or only returning ones? (Returning only, at first.)
- Is a card required for phone bookings too? (Yes, via the texted link.)
- Can patients pick any therapist, or only their own?
- US or Canada? This changes privacy law and SMS registration.
- Is treatment billing or insurance in scope? (No.)
