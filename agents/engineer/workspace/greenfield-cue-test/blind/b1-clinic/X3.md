# Clinic booking app: design recommendation

## First, price the off-the-shelf option

Spend a week trialling two or three booking products built for physiotherapy clinics (Jane and Cliniko are examples). Multi-location calendars, online self-booking, front-desk booking, SMS reminders, cards on file and no-show fees are standard in that category, and those vendors already carry the compliance work described below. For 14 therapists, expect a few hundred dollars a month (check current prices). Three months of a contractor likely costs more than several years of that, and you would own the maintenance afterwards.

Build only if a trial shows a gap you can name. If you do build, here is how I would do it.

## Assumptions

- You're in the US, so appointment records are health information under HIPAA. Elsewhere, the same concerns apply under your local privacy law.
- The contractor works about 20 hours a week, which is roughly 250 hours in total. That is tight for this scope.
- Therapists work weekly schedules at one or more clinics, and appointment types have fixed lengths.
- Clinical notes and billing live elsewhere. This app only schedules.

## Architecture

One server-rendered web app and one database. No microservices, no mobile app.

- **Framework:** Django or Rails, whichever the contractor knows. Both include an admin interface that covers much of what staff need. The front desk will still need a proper day view across all therapists; budget time for that screen, because they will use it all day.
- **Database:** Postgres.
- **Payments:** Stripe. Save cards with a SetupIntent so card numbers never touch your server, then charge fees off-session.
- **SMS:** Twilio or similar.
- **Background jobs:** a daily reminder job and a queue for charges.
- **Hosting:** a provider that will sign a Business Associate Agreement (AWS, Google Cloud, Azure, or a managed platform with a HIPAA tier). The SMS provider needs a BAA too; on Twilio that is limited to certain plans.
- **Patient login:** a one-time code by text or email. Patients who book a few times a year won't remember a password.

## The parts that are harder than they look

**Google Calendar.** Make the new app the only source of truth from launch day, and don't build two-way sync. Edits on both sides, conflicts and deleted events are where projects like this lose a month. If therapists want their schedule on their phones, give each a read-only calendar feed. Import future appointments once, then freeze the shared calendar.

**Double booking and time.** A patient online and the front desk on the phone will eventually grab the same slot at the same moment. Enforce no-overlap in the database (a Postgres exclusion constraint on therapist and time range, ignoring cancelled appointments), not only in the code that lists open slots. Store times in UTC and test the 24-hour rule across a daylight-saving change.

**The no-show fee.** This is the riskiest feature, mostly for non-technical reasons.

- Patients must agree to the policy when they save a card. Store the exact wording and the time they agreed; that is your evidence if a patient disputes the charge with their bank.
- Log who booked, cancelled or changed each appointment, and when. A dispute comes down to whether they cancelled in time.
- Don't charge automatically. The front desk marks the no-show, and a person confirms charges from a daily list. Therapists run late and patients go to the wrong clinic, and a wrong $40 charge costs more than $40 in goodwill.
- When a card declines, record the fee as owed and stop.
- If you see Medicaid patients, check your state's rules. Medicaid generally doesn't let providers charge beneficiaries for missed appointments.

**Text messages.** US carriers require business and campaign registration (A2P 10DLC) before they reliably deliver texts from a normal number. Approval can take weeks, so start it in week one. Get explicit consent to text, honour STOP replies, and keep clinical detail out ("Tomorrow 10:30 at Northside Clinic", not the treatment). Decide what happens for appointments booked less than a day ahead.

**Phone bookings.** A patient who phones may have no card on file. Decide whether that booking is allowed and whether the fee applies, or patients will learn that phoning avoids it.

## Scope for three months

Version 1:

1. Therapist schedules per clinic, and time off.
2. Patient self-booking and cancellation, with the 24-hour cutoff.
3. Front-desk booking, with patient search by name and phone.
4. Day-before SMS reminders.
5. Card capture with policy consent; no-show marking and staff-confirmed charging.
6. Import of patients and future appointments.

Defer waitlists, intake forms, reporting and anything involving insurance.

Pilot at one clinic for two weeks before the other two. Expect the patient import to need cleanup: duplicates, missing phone numbers, and family members sharing one number.

## Decisions for you

1. What did the off-the-shelf trials fail to do?
2. Does cancelling inside 24 hours count as a no-show? Your description reads as yes.
3. Can patients book initial assessments online, or only follow-ups?
4. Is a card required to book online? By phone?
5. Can patients pick any therapist, or only one they have already seen?
6. Who approves fees, and who can waive them?
7. Do you need recurring bookings (a course of six weekly sessions) at launch? Physio patients often book this way, and it would stretch the timeline.
8. Can one login manage several patients, such as a parent and child?
9. Who maintains the app after launch? A system that takes payments needs security updates, and attention when Stripe or Twilio change their APIs.
