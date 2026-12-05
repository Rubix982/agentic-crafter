I'd start by trying an existing volunteer sign-up tool. If you do build, keep it to a small Django app with a short-staffing summary emailed every day. Here's the reasoning.

**1. Try buying first.** Hosted sign-up tools (SignUpGenius, SignUp.com) have free tiers with ads, and paid plans start around $10/month (check current prices). They handle shift lists, sign-up, drop-out and reminders, and a company keeps them running after you leave. Test whether they warn the coordinator about short shifts. Try one for a month before writing code.

The sources disagree. Evans finds off-the-shelf parts "usually not worth the trouble" (*Domain-Driven Design*, p. 356), but he means parts inside a larger custom system. *Accelerate*'s build-in-house advice covers only software that sets you apart (p. 88), and scheduling doesn't set a food bank apart. I lean towards buying; your call.

**2. If you build:** use Django and SQLite on a fixed-price Python host (a few dollars a month). Avoid free tiers that lapse unless someone logs in. Fixed price matters because cloud budgets only alert; they don't cap spending (Google Cloud billing docs). Django's built-in admin pages give the coordinator her screens for free. Keep the code plain, with no extra layers (Evans, p. 79).

- **Data:** Volunteer, Shift (date, local start time, role, minimum, capacity) and Signup, one per volunteer per shift. Store local time plus the time zone name, not UTC (Skeet; W3C).
- **Last place:** Kleppmann's race-condition example is two doctors leaving one shift at once (*DDIA*, p. 247). Never block drop-outs; alert instead. Then only the capacity limit needs guarding: check the count and insert in one transaction (Django's SQLite `"transaction_mode": "IMMEDIATE"`). SQLite allows one writer at a time, so two people can't both take the last place.
- **Sign-in:** no passwords. Each weekly email has a personal link with a long random token, built from a fixed site address (OWASP Forgot Password). Drop-outs check that the sign-up belongs to that link's volunteer (OWASP Authorization). The coordinator uses a password plus two-factor sign-in (2FA).

**3. Short-staffed alert:** a daily job emails the coordinator a summary every day, even when every shift is covered. Then silence means it's broken, since a job that never starts never fails. Don't use scheduled GitHub Actions in a public repository: GitHub turns them off after 60 days without activity, which is exactly what happens once you step away. Run it at an odd minute rather than on the hour, and make sure a repeat run does no harm (GitHub docs).

Send email through a free tier of an email service, with SPF and DKIM records on the food bank's domain so Gmail trusts it (Google sender guidelines). No SMS: it costs per message and attracts fraud (Twilio).

**4. Running without you** (*Release It!*, p. 240):
- A food bank email address with 2FA owns the hosting, domain, email service and code (*Practical Cloud Security*, p. 29).
- Passwords and keys live in the host's settings, not the code.
- A weekly CSV export goes to the coordinator: a backup, and a way back to her spreadsheet.
- A one-page README covers restarting, restoring from backup and renewing the domain.

**5. Before coding,** watch the coordinator do her spreadsheet work for a week (*Pragmatic Programmer*, p. 204): roles, regulars, no-shows. First release: shifts, sign-up and drop-out, and the daily summary. Use large buttons and readable contrast (WCAG 2.2).

**Skipped on purpose:** scaling, caching, monitoring tools and uptime targets. At a few requests an hour, percentages mean nothing (*SRE Workbook*, p. 86).

**Open questions**
- **Buy or build:** open. Sections 2–4 depend on it.
- **How long a sign-in link lasts:** open. OWASP wants short-lived links that work only once, but reusable weekly links are easier for volunteers. I'd suggest about 7 days.
- **Which country you're in:** open. Under GDPR or UK GDPR you need data-processing agreements with your services and must answer deletion requests within a month.
- **Volunteers under 13** (US children's privacy law, COPPA): probably none; please confirm.

**Not covered:** none of the sources compare volunteer-scheduling products.

I re-read the source passages for Evans p. 356, *DDIA* p. 247 and GitHub's 60-day rule. The other citations rest on earlier recorded checks of those sources.