# Design-question ledger: b5-foodbank__c2__s1

_Updated after reply 1._

### Q1 · How many users at launch and in a year, and could one machine carry that?
**Status:** decided
About 40 regular volunteers plus one coordinator. One Flask app and one SQLite file on a cheap PythonAnywhere plan (budget about $10/month). Most later questions are "not needed yet".
Source: Xu, System Design Interview, ch. 1 pdf pp. 9, 20–22, 28–30; ch. 3 pdf pp. 42–43, 49–50; Kleppmann, Data-Intensive Applications, ch. 8 p. 311; ch. 1 pp. 17–18 (card "Users and one machine")

### Q2 · How much downtime can the business accept, and what would an hour cost?
**Status:** decided
Assumed from context, not raised with the user: low stakes. An hour down means people check back later or email the coordinator. No redundancy or failover.
Source: Xu, System Design Interview, ch. 1 pdf pp. 9–10, 12–13, 16, 22–24; ch. 2 pdf p. 38; Nygard, Release It!, ch. 13 pp. 229–230; Beyer et al., SRE Workbook, ch. 2 pp. 19–20, 37–38; ch. 3 p. 59; ch. 12 pp. 257–258 (card "Downtime")

### Q3 · How many teams will build and change this at once?
**Status:** decided
One volunteer who knows some Python; must survive that person stepping away. So: plain stack (Flask, stdlib sqlite3, no ORM, no JS build). Handover readiness depends on Q11 and Q20.
Source: Martin, Clean Architecture, ch. 15 pdf p. 143; Evans, Domain-Driven Design, ch. 14 pdf p. 339; Hunter, Advanced Microservices, ch. 1 p. 5; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90; Brooks, Mythical Man-Month, ch. 4 pp. 44, 47–50 (card "Teams")

### Q4 · Is this mostly data-entry screens, or are the business rules complex?
**Status:** decided
Mostly screens. Plain route functions with SQL; no separate domain layer.
Source: Evans, Domain-Driven Design, ch. 4 pdf pp. 79–80; ch. 16 pdf pp. 385–386 (card "Screens or rules")

### Q5 · Which part of the business is the reason to build custom software at all (vs a free sign-up service)?
**Status:** open
Raised briefly in reply 1 ("Stepping away"). A hosted free sign-up tool would meet "keeps working if I step away" with no maintenance. User is building anyway; worth knowing what custom gives them.
Source: Evans, Domain-Driven Design, ch. 15 pdf pp. 351, 353, 356; Forsgren et al., Accelerate, ch. 5 pdf pp. 87–88 (card "Core")

### Q6 · What does "short-staffed" mean to the coordinator?
**Status:** open
Proposed in reply 1: per-shift `needed` column; short = signed_up < needed (already in schema and page). If she means a missing role (driver, lifter), shifts need roles. Heads-up logic (Q13) depends on this.
Source: Evans, Domain-Driven Design, ch. 2 pdf p. 48; ch. 14 pdf pp. 295, 299; Hunt & Thomas, Pragmatic Programmer, ch. 7 p. 210 (card "Words")

### Q7 · Which rules must never break, even briefly?
**Status:** open
Decided: no one signs up twice for the same shift (UNIQUE(shift_id, volunteer_id)). Not yet asked: should a full shift refuse extra signups (hard cap)?
Source: Evans, Domain-Driven Design, ch. 6 pdf pp. 116–124; Kleppmann, Data-Intensive Applications, ch. 7 pp. 231–233, 247–251, 266; ch. 12 pp. 525–527 (card "Never broken")

### Q8 · Which few things must users always be able to do?
**Status:** decided
From the user's message: volunteers see upcoming shifts, sign up, drop out; coordinator sees who's coming and gets a heads-up when a shift is short.
Source: Xu, System Design Interview, ch. 3 pdf pp. 43–44, 50; Beyer et al., SRE Workbook, ch. 2 p. 39; ch. 3 p. 45; Hunt & Thomas, Pragmatic Programmer, ch. 7 pp. 203–204; Brooks, Mythical Man-Month, ch. 4 p. 46; Kleppmann, Data-Intensive Applications, ch. 1 pp. 14–15 (card "Must-do actions")

### Q9 · How will anyone see, from outside, that key features work in production?
**Status:** open
Not raised yet; low priority. Matters most for the short-staffed email: if it silently stops, the coordinator would read silence as "no shift is short".
Source: Nygard, Release It!, ch. 13 pp. 230–232; also pp. 25, 31, 82; Beyer et al., SRE Workbook, ch. 2 pp. 21, 24–25; ch. 5 p. 86; Xu, System Design Interview, ch. 1 pdf p. 26 (card "Seeing it work")

### Q10 · Is the data mostly linked records or self-contained items?
**Status:** decided
Linked records: volunteers, shifts, signups (join table). SQLite fits.
Source: Xu, System Design Interview, ch. 1 pdf p. 8; Kleppmann, Data-Intensive Applications, ch. 2 pp. 34–35, 38–39, 41 (card "Data shape")

### Q11 · How much saved data could you afford to lose, and how would you recover it?
**Status:** open
Raised in reply 1: foodbank.db is the only copy of who's signed up; suggested regular copies elsewhere. Schedule and destination not decided.
Source: Kleppmann, Data-Intensive Applications, ch. 5 pp. 154–155, 157–158; Adkins et al., Secure and Reliable Systems, ch. 9 pp. 208–209 (card "Data loss")

### Q12 · Can it all start as one program?
**Status:** decided
Yes: one Flask app, one SQLite file.
Source: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90 (card "One program or many")

### Q13 · Is the short-staffed heads-up sent the moment a shift goes short, or by a later scheduled check?
**Status:** open
Not raised yet. Options: on each drop-out vs a daily scheduled task checking shifts a few days out. Depends on Q6 and Q14.
Source: Xu, System Design Interview, ch. 1 pdf pp. 25–26; Nygard, Release It!, ch. 5 pp. 141–143; also p. 40 (card "Now or later")

### Q14 · Which outside services can't you work without (email sending), and are they reliable enough?
**Status:** open
Not raised yet. Need an email route that works from the chosen PythonAnywhere plan. If a send fails, the drop-out itself must still succeed.
Source: Nygard, Release It!, ch. 4 pp. 102–105; Beyer et al., SRE Workbook, ch. 2 pp. 40–41; ch. 7 pp. 136, 140–141; Adkins et al., Secure and Reliable Systems, ch. 8 pp. 171–172; ch. 4 p. 48 (card "Dependencies")

### Q15 · Must the system keep personal data, and for how long?
**Status:** open
Not raised yet. Schema stores name + email per volunteer; no phone numbers. Undecided: removing people who stop volunteering.
Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463 (card "Sensitive data")

### Q16 · Which data and actions would do most harm if misused?
**Status:** open
Main harms: dropping someone else out of a shift; exposing the volunteer email list. Decided so far: public shift list shows counts, not names. The rest depends on Q17.
Source: Adkins et al., Secure and Reliable Systems, ch. 2 pp. 25–26; ch. 5 pp. 63–65, 75, 81–85; ch. 9 pp. 211–212 (card "Misused access")

### Q17 · Where will login and permission checks live (how do volunteers identify themselves; how is the coordinator view protected)?
**Status:** open
Raised in reply 1. Blocks the sign-up/drop-out page and the coordinator view. Options: type-your-email (weak) vs per-person private emailed link; coordinator pages need their own protection.
Source: Adkins et al., Secure and Reliable Systems, ch. 6 pp. 96–97, 112, 119; ch. 8 pp. 152, 159 (card "Checks")

### Q18 · What is the thinnest real feature you can build, deploy and test end to end?
**Status:** decided
Upcoming-shifts page with signup counts, deployed to PythonAnywhere. Code given in reply 1.
Source: Freeman & Pryce, Growing Object-Oriented Software, ch. 4 pp. 31–33, 37; ch. 9 p. 79; Martin, Clean Architecture, ch. 17 pdf p. 165; Evans, Domain-Driven Design, ch. 15 pdf p. 360 (card "Thinnest slice")

### Q19 · Is this replacing an existing system (weekly email + spreadsheet), all at once or gradually?
**Status:** open
Not raised yet. Questions: run alongside the weekly email for a while; import the volunteer list from the spreadsheet; during overlap, which record (app or spreadsheet) is official.
Source: Evans, Domain-Driven Design, ch. 14 pdf pp. 296, 322, 325 (card "Replacing a system")

### Q20 · Will the first release have automated build, deploy and rollback, with configuration versioned?
**Status:** open
Raised in reply 1: code in a GitHub repo with a README on deploying. Config today is the LOCAL_TZ constant in app.py; a secret key will be needed once forms/login arrive.
Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 49, 58; ch. 9 pp. 187–188; Forsgren et al., Accelerate, ch. 4 pdf p. 81; Nygard, Release It!, ch. 14 p. 240; also p. 151; Xu, System Design Interview, ch. 1 pdf p. 26 (card "Release machinery")

### Q21 · Server clock is UTC but shift times are local: how are they compared?
**Status:** decided
Store local times as 'YYYY-MM-DD HH:MM' text; compare against now() in LOCAL_TZ. Actual timezone still to be set (placeholder America/New_York).
Source: none
