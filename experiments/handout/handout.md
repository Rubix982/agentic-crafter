# Open design questions from two project chats

These are two lists of design questions that an AI assistant kept while helping
a developer start a project. Each entry says whether the question was decided,
is still open, or was set aside by the developer. Most entries point to the
book pages the question comes from. The assistant's replies themselves are not
included.

Please read one or both lists, then answer for each list:

1. Which entries would you act on before more code is written? List their
   numbers (Q1, Q2, ...).
2. For which entries would you actually open the cited pages?
3. What would you raise that is not on the list?
4. Is there an entry you think is wrong, or not worth the developer's time?

Short answers are fine.

## List A · Van tracking for a delivery company

**Project description, as the developer pasted it:**

> We're a regional delivery company with about 2,000 vans. Each van has a tablet that can send its GPS position.
>
> We want dispatchers in our control room to see all vans on a live map, and to get an alert when a van has been stopped somewhere unexpected for more than 20 minutes. At the end of each month we need mileage and hours-on-the-road reports per driver, which go to payroll.
>
> Some of our routes go through rural areas with poor mobile coverage. Our in-house IT team is four people, mostly experienced with business applications and SQL databases, and we use one of the mainstream cloud providers.

**Developer, message 1:** Hi, we're on Azure and our team knows SQL Server well, so the plan is for each tablet to POST its position every 30 seconds to an API on App Service, which inserts into an Azure SQL table, and the dispatcher map polls for the latest position of every van. Can you give me the table definition and a query that returns the latest position per van quickly with 2,000 vans? I'd like to keep it all in plain SQL so the whole team can support it.

**Developer, message 2:** Thanks. For the stopped-van alert I'm planning a timer-triggered Azure Function that runs every minute, can you write the query it runs to find vans that haven't moved more than about 100 metres in the last 20 minutes? We'll treat every stop like that as an alert to start with and work out which ones are expected later.

### Question list kept during the chat

Project: regional delivery company, ~2,000 vans, tablet GPS every 30 s, live dispatcher map, 20-minute unexpected-stop alert, monthly per-driver mileage and hours for payroll. Azure App Service + Azure SQL, four-person IT team strong in SQL Server. Rural routes with poor coverage.

_Updated after reply 2._

### Q1 · Could one machine carry the load at launch and in a year?
**Status:** decided
**Decided:** Yes. One App Service API and one Azure SQL database; ~67 inserts/s and a handful of dispatcher screens polling. Scale the database tier up if needed.
Source: Xu, System Design Interview, ch. 1 pdf pp. 9, 20–22, 28–30; ch. 3 pdf pp. 42–43, 49–50; Kleppmann, Data-Intensive Applications, ch. 8 p. 311; ch. 1 pp. 17–18 (card "Users and one machine")

### Q2 · Roughly how many requests at peak, reads per write, and how much stored data?
**Status:** decided
**Decided:** Estimate given to user: ~67 writes/s steady, bursts when vans regain coverage and upload queues; ~5.8M rows/day, ~175M/month, ~10 GB/month. Reads are small (one latest-position query per dispatcher poll).
Source: Xu, System Design Interview, ch. 1 pdf pp. 12, 15; ch. 2 pdf pp. 39–40; ch. 3 pdf p. 44; Beyer et al., SRE Workbook, ch. 12 pp. 246, 250; Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 64–68; Kleppmann, Data-Intensive Applications, ch. 1 pp. 11–13, 18 (card "Peak load and size")

### Q3 · How many teams will build and change this at once?
**Status:** decided
**Decided:** One team of four. Plain SQL / T-SQL so the whole team can support it; no extra platforms.
Source: Martin, Clean Architecture, ch. 15 pdf p. 143; Evans, Domain-Driven Design, ch. 14 pdf p. 339; Hunter, Advanced Microservices, ch. 1 p. 5; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90; Brooks, Mythical Man-Month, ch. 4 pp. 44, 47–50 (card "Teams")

### Q4 · Can it all start as one program, or must some part run separately now?
**Status:** decided
**Decided:** One API + one database. Stop-alert detection (reply 2): timer-triggered Azure Function every minute running a T-SQL batch against the same database.
Source: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90 (card "One program or many")

### Q5 · How does the map get the latest position per van quickly?
**Status:** decided
**Decided:** OUTER APPLY TOP (1) per van against clustered PK (VanId, RecordedAtUtc): 2,000 index seeks. Avoid ROW_NUMBER over the whole table. Fallback if slow: one-row-per-van current-position table updated on insert.
Source: none

### Q6 · When a tablet upload fails or hangs, what happens, and is retrying safe?
**Status:** open
**Depends on:** Proposed DB side makes retries safe (PK on VanId + GPS fix time, IGNORE_DUP_KEY = ON). Depends on the tablet app queuing fixes offline and sending GPS fix time; asked whether the team builds the tablet app. Payroll completeness (Q10) and the alert (Q8) depend on this.
Source: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519 (card "Slow and failed calls")

### Q7 · How old can a van's position on the map get before it counts as broken?
**Status:** open
**Depends on:** Query returns SecondsSinceFix so the map can grey out quiet vans; dead-zone vans will be stale by design. Stop alert treats a van as still reporting if its latest fix is under 2 min old. No rule yet for how long a van can be silent before someone looks; a van whose tablet goes quiet while stopped raises no alert at all.
Source: Beyer et al., SRE Workbook, ch. 12 pp. 248, 251–252; ch. 13 p. 284; Kleppmann, Data-Intensive Applications, ch. 5 pp. 161–167; Xu, System Design Interview, ch. 1 pdf pp. 15–16 (card "Staleness")

### Q8 · What do "stopped unexpectedly", "mileage" and "hours on the road" mean to dispatch and payroll?
**Status:** open
**Depends on:** "Stopped" decided in reply 2: every fix in the last 20 min within 100 m of the latest fix, latest fix under 2 min old, fixes cover the whole window; silent vans do not raise the stop alert. "Expected" moved to Q14 (waved off). Still open: payroll definitions (GPS distance vs odometer; first-to-last movement vs engine time vs logged-in shift). Report queries depend on this.
Source: Evans, Domain-Driven Design, ch. 2 pdf p. 48; ch. 14 pdf pp. 295, 299; Hunt & Thomas, Pragmatic Programmer, ch. 7 p. 210 (card "Words")

### Q9 · How is a driver tied to a van for a given shift?
**Status:** open
**Depends on:** Per-driver payroll reports cannot be written without it. Suggested a shift record, e.g. driver logs in on the tablet.
Source: none

### Q10 · How much position data could you afford to lose, and how would you recover it?
**Status:** open
**Depends on:** Payroll mileage/hours need complete fixes, so tablet buffering (Q6) matters; month-end run should wait until every van has synced past month end. Database-level loss covered by Azure SQL point-in-time restore (not discussed yet).
Source: Kleppmann, Data-Intensive Applications, ch. 5 pp. 154–155, 157–158; Adkins et al., Secure and Reliable Systems, ch. 9 pp. 208–209 (card "Data loss")

### Q11 · What keeps piling up while the system runs, and what removes it?
**Status:** open
**Depends on:** ~175M raw rows/month with nothing deleting them. Proposed: keep raw fixes a few months, per-driver daily summaries for payroll's retention period. Retention length depends on Q12 and payroll requirements.
Source: Nygard, Release It!, ch. 4 pp. 106–109; ch. 5 pp. 124–125, 129; ch. 7 pp. 155–156; also pp. 185, 198 (card "Things that pile up")

### Q12 · Must the system keep personal data, and for how long?
**Status:** open
**Depends on:** Location history of named drivers is personal data; allowed retention unknown. Drives Q11.
Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463 (card "Sensitive data")

### Q13 · How do tablets authenticate to the API, and where do permission checks live?
**Status:** open (not raised with user yet)
**Depends on:** Anyone who can POST to the API can fake a van's position or flood it; needs per-device credentials. Also who may see the live map.
Source: Adkins et al., Secure and Reliable Systems, ch. 6 pp. 96–97, 112, 119; ch. 8 pp. 152, 159 (card "Checks")

### Q14 · Which stops are expected (depots, scheduled drops, breaks), and where does that information come from?
**Status:** waved off (reply 2: "treat every stop as an alert to start with and work out which ones are expected later")
**Depends on:** Alert volume and usefulness. Every depot visit, long delivery and break over 20 min alerts; possibly hundreds a day across 2,000 vans, risking dispatchers ignoring alerts. StopAlert table records stop locations, so repeat locations can seed the expected list later.
Source: Evans, Domain-Driven Design, ch. 2 pdf p. 48; ch. 14 pdf pp. 295, 299; Hunt & Thomas, Pragmatic Programmer, ch. 7 p. 210 (card "Words")

### Q15 · Does the tablet keep posting while the van is parked or the engine is off?
**Status:** open
**Depends on:** The stop alert only fires for vans still reporting. If the app stops sending when stationary or the tablet sleeps, stopped vans look silent and never alert. Raised in reply 2.
Source: none

### Q16 · Does the stop alert fire once per stop or on every run?
**Status:** decided
**Decided:** Once per stop. StopAlert table with a filtered unique index (one open alert per van); each run first clears alerts for vans now >100 m from the alert position, then inserts new alerts and returns them via OUTPUT.
Source: none

### Q17 · How will you see, from outside, that the stop-alert Function is actually running?
**Status:** open (not raised with user yet)
**Depends on:** If the timer Function fails, dispatchers see no alerts and may read that as "no vans stopped". Needs a check that the job ran recently (e.g. alert on Function failures or on no successful run in N minutes).
Source: Nygard, Release It!, ch. 13 pp. 230–232; also pp. 25, 31, 82; Beyer et al., SRE Workbook, ch. 2 pp. 21, 24–25; ch. 5 p. 86; Xu, System Design Interview, ch. 1 pdf p. 26 (card "Seeing it work")

---

## List B · Booking for three physio clinics

**Project description, as the developer pasted it:**

> I run three physiotherapy clinics in the same city, with 14 therapists in total. Right now patients phone the front desk to book, and we keep everyone's calendar in a shared Google Calendar.
>
> I want a web app where patients can see open slots and book or cancel appointments themselves, therapists can block out time off, and the front desk can still book on a patient's behalf when someone phones in. We'd like to send a text message reminder the day before each appointment, and charge a $40 fee to the card on file when someone doesn't show up without cancelling at least 24 hours ahead.
>
> We have about 2,500 active patients. Our developer is a part-time contractor, and we'd like to launch in about three months.

**Developer, message 1:** I'm the part-time developer doing this for the clinics. I've settled on Django and Postgres on Render, Stripe for saving patients' cards, and Twilio for the reminder texts. Can you write the models for clinics, therapists, weekly working hours, time off and appointments? I want to work out open slots on the fly from working hours minus appointments and time off, rather than storing a row for every slot.

**Developer, message 2:** Thanks. I don't want to spend time on time zones since all three clinics are in the same city, so I'm turning USE_TZ off and storing everything as local time. With that, can you write the view that returns open slots for one clinic on a given date as JSON? Assume every appointment is the same length for now.

### Question list kept during the chat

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
