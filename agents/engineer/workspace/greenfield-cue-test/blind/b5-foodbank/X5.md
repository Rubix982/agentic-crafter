# Food bank shift sign-up: design recommendation

## Recommendation

Don't write software for this yet. Start with an existing hosted sign-up tool, set up under a food bank account and run by the coordinator. If it misses something you actually need, the next step is a Google Sheet with a small script. A custom Python web app comes last: it is the only option where you are the maintenance plan, which conflicts with "keeps working if I step away."

## Why

What you describe is a list of shifts, a target headcount per shift, people adding and removing themselves, and the coordinator seeing the totals. That is the core feature of existing tools such as SignUpGenius and SignUp.com.

The deciding requirement is the last one. A custom app needs someone to keep the hosting paid and renewed, update Python and its libraries when they go out of support, notice when email delivery breaks, and answer "I can't log in." If that person is you, the app starts decaying the day you leave, and nobody at the food bank can repair it. A hosted tool is maintained by its company, and the coordinator can run it from a browser without you.

## Option 1 (recommended): a hosted sign-up tool

- Create the account with a shared food bank email address, not your personal one. Make the coordinator an admin, plus one backup person.
- Set up the recurring shifts with a slot count for each.
- Send volunteers one link. They sign up and cancel there, and these tools usually send reminder emails on their own.

Check these before committing; I'm not sure which free tiers include each, and tiers change:

- Can volunteers cancel themselves, and is the coordinator notified when they do?
- Is there any alert for unfilled slots? If not, the coordinator can look at the sheet a few days before each shift. With a few shifts a week, that may be enough.
- Can other volunteers' email addresses and phone numbers be hidden?
- Can you export the data as CSV, so you aren't locked in?
- Are there ads on the free tier, and does the paid tier fit in $10/month or have a nonprofit discount?

Trial it with a few volunteers for two weeks first.

## Option 2: Google Sheet + Apps Script

Use this if the hosted tool fails a check you care about, most likely the short-staffed alert.

- The Sheet holds the data: one tab of shifts (date, time, minimum needed), one tab of sign-ups. The coordinator already uses spreadsheets, so she can fix it directly.
- Volunteers sign up through a Google Form, or a small Apps Script web page listing open shifts. Dropping out is the clumsy part with plain Forms; a separate "cancel" form works.
- A daily time-driven Apps Script trigger counts sign-ups for each shift in the next N days and emails the coordinator a list of any below minimum.
- It's free and runs on Google's servers, so there is no hosting to renew. A registered charity may get free Workspace through Google for Nonprofits.

The downside is that Apps Script is JavaScript, not Python. The alert script is small (a few dozen lines), though. Google occasionally changes permissions, so it isn't zero-maintenance, but a break is visible (the alert emails stop) and a successor can fix it from a short README.

## Option 3: a custom Python app (only if 1 and 2 both fail)

If you end up here, keep it small:

- Django with SQLite. Django's built-in admin gives the coordinator a usable screen for shifts and sign-ups without you building one.
- A managed host such as PythonAnywhere, which looks after the server and OS. Its paid tier was about $5/month when I last checked; the free tier needs periodic manual renewal, the kind of chore that lapses when you leave.
- A daily scheduled task for the short-staffed check, sending email through a free-tier email service.
- Volunteers log in with a personal link sent by email, not a password, so there are no password resets to handle.
- Write the handover README before launch, and give the coordinator the hosting and email-service logins.

## Decisions to make

- **What "short-staffed" means.** Minimum per shift, and how far ahead to warn (a week? two days?). Also whether a late drop-out, say inside 24 hours, should alert the coordinator straight away.
- **Who owns the accounts.** Everything sits in a food bank account with at least two admins.
- **How much login is needed.** For 40 people who know each other, low friction matters more than security; the worst case is someone removing another's sign-up, which is easy to spot.
- **Who sees what.** Names on a shift list are probably fine. Emails and phone numbers should not be visible to other volunteers.

## Things to watch out for

- **Adoption is most of the work.** Some regulars won't use a link. Let the coordinator add people by hand, and run the new system alongside the weekly email for a month.
- **Standing regulars.** If many people do the same shift every week, check the tool supports recurring sign-ups. Otherwise they'll have to sign up again each week, and some will stop.
- **Roles.** If some shifts need a driver or someone with food-safety training, you need per-role slots, not one headcount per shift.
- **Handover.** Write one page covering which tool, which account, how to add next month's shifts, and who to ask. Keep it where the coordinator can find it.

## Assumptions and open questions

- Assumed: fixed shifts, a few per week, each with a target headcount; volunteers have email; the coordinator is comfortable with browser tools.
- Open: Are there role or training requirements for some shifts? Does the food bank already have a shared email or Google account? Does the coordinator want alerts by email or by text? (Texts cost money; email is free.)
