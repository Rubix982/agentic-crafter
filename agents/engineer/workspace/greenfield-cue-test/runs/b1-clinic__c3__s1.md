# Clinic booking app: design recommendation

## Short version

This is a small system. Fourteen therapists see roughly 150 patients a day, and 2,500 patients is a tiny database. One modest server and one Postgres database will carry it for years. Build one program in a framework your contractor already knows well (Django, for example, gives you staff screens nearly free), on a managed host with managed Postgres and automatic backups. Spend the care on three things that can actually hurt you: double-booked therapists, wrong or repeated card charges, and patient health data.

## First, price the alternative

Online booking, text reminders and no-show fees on a card on file are standard features of physio practice software (Jane and Cliniko are two examples). Nothing in your description is unique to your clinics. A part-time contractor working to a three-month deadline will build a narrower version, and you will own its upkeep and security for good. Trial one product for a week first. If you still build, for cost, control or a workflow it can't fit, the rest applies.

## Assumptions

- You're in the US and covered by HIPAA (likely if you bill insurance). Every vendor that holds patient data, including the host and the SMS provider, must sign a business associate agreement.
- Clinical notes and billing stay where they are now; this app only schedules.
- One time zone; some therapists work at more than one clinic; appointment types have fixed lengths.

## Shape

One web app with four roles: patient, front desk, therapist, admin. One database is the official record of every appointment. A background job sends reminders.

Keep the scheduling rules (which slots are open, who may cancel when, whether a fee applies) in one module with no web or database code, tested directly. Everything else can be ordinary screens. Store the fee amount and the 24-hour window as settings, not constants; they are policy and will change.

Open slots are computed, not stored: working hours at each clinic, minus time off, minus existing appointments.

## Rules that must never break

**No therapist is double-booked.** Two patients clicking the same slot a second apart will both see it free and both write. A check in code won't stop that. A Postgres exclusion constraint on (therapist, time range) for active appointments will: the second write fails and that patient is offered another slot. It also covers a therapist split across clinics. If treatment rooms are limited, they need the same constraint.

**Time off never silently cancels a booking.** When a therapist blocks time that already holds appointments, list the clashes for the front desk to rebook.

**Nobody is charged twice, or for a visit they attended.**

## Reminders and no-show fees

A job runs hourly during the day and texts every appointment for tomorrow that has no reminder recorded. A unique constraint on the reminder record stops double sends if the job reruns. Say only the time and clinic, never the treatment. Collect consent to texts at sign-up and honour STOP replies.

The software cannot know that a patient didn't come, so staff mark an appointment "no-show". The system then applies the policy and charges. Use Stripe or similar so card numbers never touch your server: patients save a card through its hosted form, you keep only its customer ID, and you charge later. Before calling Stripe, write a charge row keyed uniquely by appointment, and pass that key as Stripe's idempotency key, so a retry after a timeout can't charge twice. Declined cards go on a front-desk list rather than being retried forever. Record when each patient accepted the fee policy and which wording they saw. Give the front desk a waive button, and log every charge and waiver with who did it.

## Google Calendar and switching over

Two calendars that both take bookings will drift, and nobody will know which is right. Make the app the only place bookings are made. If therapists want their day in Google Calendar, push a one-way, read-only copy; it doubles as the front desk's fallback if the app is down. Move one clinic first, importing its future appointments, and run it two weeks before moving the others.

## Security

Two-factor login for staff. Patients sign in with a one-time link or code, no passwords. Put permission checks in one shared layer that denies by default: patients see and cancel only their own appointments, only staff see the patient list. Rate-limit login codes, since texted codes are a known way for attackers to run up your SMS bill, and cap how many future appointments one patient can hold. Restore a backup once before launch.

## Build order

Three months of part-time work is tight for all of this, so build in this order:

1. Front desk books one therapist's appointment, deployed to the real host with automated deploys, a staging copy and the double-booking constraint.
2. Therapist hours, time off, all three clinics.
3. Patient self-booking and cancellation.
4. Text reminders.
5. Card on file and no-show fees, last: riskiest, and you can launch without them. If month three gets tight, this slips, not booking.

Test through the real web endpoints, using Stripe's test mode, a fake SMS sender and a clock tests can set. Watch from outside: an external check that the booking page loads, and an alert if reminders haven't gone out by midday.

## Open questions

- Does a cancellation inside 24 hours incur the fee, or only a true no-show? Can patients cancel online inside the window?
- Must every patient have a card on file to book? Phone bookings through the front desk will often lack one.
- Can new patients book online, or only existing ones? Can a parent book for a child?
- Does other software already hold your appointments? Then this must connect to it or replace that part.
