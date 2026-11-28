# Volunteer shift sign-up: design recommendation

## Check whether you need to build anything

Your hardest requirement is the last one: it has to keep working if you step away. Volunteer shift sign-up is a common need, and free hosted tools already cover most of it (SignUpGenius, SignUp.com and similar; check their current free-tier terms). They handle sign-up, cancellation and reminders, and nobody has to maintain them. Before writing code, spend an hour setting up next month's shifts in one of them and see what is missing. The likely gaps are a short-staffed alert that works the way your coordinator wants, ads, and volunteers' contact details held by a third party. If those gaps are tolerable, stop there.

If you do build, this is the smallest design I would trust to outlive your involvement.

## What to build

**One Django app, one SQLite file, one managed Python host.**

- 40 volunteers and perhaps 10–20 shifts a week is a few thousand rows a year. One small machine carries that many times over. No cache, no queue, no second server.
- Django rather than Flask because its built-in admin gives the coordinator screens for creating shifts, editing volunteers and moving people between shifts, without you writing them. That is most of her side of the app.
- SQLite is enough at this size, and backup is copying one file.
- Host on PythonAnywhere's paid plan (about $5 a month, includes scheduled tasks). Avoid free tiers that sleep, expire or need periodic renewal; they quietly break after you leave. Avoid a bare VPS too, because someone would have to keep the operating system patched.

**Data.** Three tables: Volunteer (name, email, optional phone, access token), Shift (date, start, end, description, minimum needed, optional maximum), Signup (volunteer, shift, signed-up time, cancelled time). A unique constraint on (volunteer, shift) stops double-clicks creating duplicates. Mark cancellations rather than deleting rows, so the coordinator can see who dropped out late.

**Login.** Forty volunteers will not keep passwords. Give each one a personal link with a long random token; it opens a page of upcoming shifts with Sign up and Drop out buttons. If a link is forwarded, the worst outcome is someone else changing that volunteer's shifts. The coordinator can regenerate a link from the admin. She logs in with a real password, and two-factor if you add it, because her account can read everyone's contact details.

**Alerts.** A scheduled job runs each morning, finds shifts in the next N days below their minimum, and emails the coordinator a digest. Send it even when everything is covered ("all shifts this week are covered"), so a missing morning email tells her something is broken. Also email her immediately when someone drops a shift less than 48 hours away, since a daily digest would be too late. Send mail through a free transactional email tier or a dedicated Gmail account; give the send a timeout and log failures. Day-before reminders to volunteers are a cheap next step and probably cut no-shows more than anything else here.

**Overbooking.** Two people taking the last slot at once is possible but unlikely here, and one extra volunteer is rarely a problem. If a hard maximum matters (limited space), do the count and the insert in one transaction.

## Decisions for you and the coordinator

1. What "short-staffed" means: below a per-shift minimum, and how many days ahead she wants to know.
2. Whether volunteers can see who else is on a shift. It helps people coordinate, but shows names to anyone with a link. I would show first names only.
3. How shifts get created. If most repeat weekly, a "copy last week forward" button covers it without building recurring-schedule logic.
4. Volunteers without email or smartphones. The coordinator must be able to sign people up on their behalf; the admin already allows this.
5. Late drop-outs: allow them, since an early warning beats a no-show, and alert her.

## Making it survive you

- Register every account (hosting, email sender, code repository, any domain) to a food bank email address the coordinator or board controls, with billing on the food bank's card. If they are in your name, the system stops when your card expires.
- Write a README with three procedures: deploy a change, restore the database from backup, and what to do if the site is down (fall back to the weekly email).
- Back up nightly: the scheduled job copies the SQLite file off the host, for example to the food bank's Google Drive. Losing a day of sign-ups would be an annoyance, so daily is enough. Test one restore.
- Add a CSV export to the admin, so the coordinator can always get her spreadsheet back and the data can move if the app is retired.
- Keep secrets (email password, Django secret key) in environment variables on the host, not in the code.
- Use server-rendered pages, no JavaScript framework and few dependencies, so anyone who knows basic Django can read it in an afternoon.

## Personal data

Store only name, email and optional phone. Nothing about food bank clients belongs in this system; if someone later wants that, it is a separate project with much higher stakes. Delete volunteers who leave or ask to be removed.

## First slice and rollout

Build the thinnest version on the real host first: the coordinator creates a shift in the admin, a volunteer opens their link and signs up, and the coordinator sees the name. Write a few tests through the real URLs with Django's test client: sign up, drop out, and the daily job finding a short shift. Then add the alerts and reminders, one at a time.

Keep the weekly email, but replace "reply to me" with the sign-up link. Run one month of shifts this way, with the spreadsheet as backup, before retiring it.

## Assumptions

- Roughly 10–20 shifts a week; most volunteers use phones.
- An hour of downtime is an inconvenience; the weekly email is the fallback.
