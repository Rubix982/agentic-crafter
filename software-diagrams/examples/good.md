# Clinic booking: how it fits together

A small clinic wants patients to book appointments online instead of by phone. The booking service is the web app patients use to find a free slot and book it; reception staff use the same service to see the day's list. It talks to two systems the clinic already pays for: the practice's calendar and an SMS provider for reminders.

```mermaid
---
title: System context diagram for the clinic booking service
config:
  flowchart:
    wrappingWidth: 260
---
flowchart TB
  patient(["<b>Patient</b><br/>[Person]<br/>Books and cancels appointments"]):::person
  staff(["<b>Reception staff</b><br/>[Person]<br/>Checks the day's bookings"]):::person
  booking["<b>Booking service</b><br/>[Software system]<br/>Shows free slots and takes bookings"]:::system
  calendar["<b>Practice calendar</b><br/>[External system]<br/>Holds each doctor's schedule"]:::external
  sms["<b>SMS provider</b><br/>[External system]<br/>Sends text messages"]:::external
  patient -->|"books a slot on"| booking
  staff -->|"views bookings on"| booking
  booking -->|"reads free slots and writes bookings to"| calendar
  booking -->|"asks it to send reminders"| sms
  subgraph key[Key]
    direction LR
    k1(["Person"]):::person
    k2["System described here"]:::system
    k3["System outside the clinic's control"]:::external
  end
  calendar ~~~ key
  style key fill:#ffffff,stroke:#aaaaaa,stroke-dasharray:4 3
  classDef person fill:#08427b,color:#fff,stroke:#052e56
  classDef system fill:#1168bd,color:#fff,stroke:#0b4884
  classDef external fill:#8a8a8a,color:#fff,stroke:#5c5c5c
```
*Figure 1. The booking service sits between the clinic's people and the two systems it already pays for; it owns no schedule of its own.*

Inside, the service is two pieces: a web app, and a small job that sends reminders the evening before.

```mermaid
---
title: Container diagram for the booking service
config:
  flowchart:
    wrappingWidth: 260
---
flowchart TB
  patient(["<b>Patient</b><br/>[Person]<br/>Books and cancels appointments"]):::person
  subgraph booking[Booking service]
    web["<b>Web app</b><br/>[Container: Python, Flask]<br/>Booking pages and staff list"]:::container
    jobs["<b>Reminder job</b><br/>[Container: Python, cron]<br/>Runs nightly at 18:00"]:::container
    db[("<b>Bookings database</b><br/>[Container: Postgres]<br/>Bookings and reminder state")]:::container
  end
  calendar["<b>Practice calendar</b><br/>[External system]<br/>Holds each doctor's schedule"]:::external
  sms["<b>SMS provider</b><br/>[External system]<br/>Sends text messages"]:::external
  patient -->|"books over HTTPS"| web
  web -->|"reads slots, writes bookings (REST)"| calendar
  web -->|"stores bookings in"| db
  jobs -->|"reads tomorrow's bookings from"| db
  jobs -->|"sends reminder texts through (REST)"| sms
  subgraph key[Key]
    direction LR
    k1(["Person"]):::person
    k2["Container inside the service"]:::container
    k3["System outside the clinic's control"]:::external
  end
  sms ~~~ key
  style key fill:#ffffff,stroke:#aaaaaa,stroke-dasharray:4 3
  style booking fill:#f4f8fc,stroke:#438dd5
  classDef person fill:#08427b,color:#fff,stroke:#052e56
  classDef container fill:#438dd5,color:#fff,stroke:#2e6295
  classDef external fill:#8a8a8a,color:#fff,stroke:#5c5c5c
```
*Figure 2. Two containers and one database; the reminder job never talks to the calendar, only to the bookings database.*

The one flow worth drawing step by step is booking, because the calendar is the source of truth and can change while the patient is choosing.

```mermaid
---
title: Booking a slot, step by step
---
sequenceDiagram
  autonumber
  actor P as Patient
  participant W as Web app
  participant C as Practice calendar
  participant D as Bookings database
  P->>W: picks a free slot
  W->>C: books the slot if still free
  C-->>W: confirmed, or taken
  W->>D: stores the booking
  W-->>P: shows the confirmation
```
*Figure 3. The calendar decides (step 2); the database only records what the calendar confirmed (step 4).*
