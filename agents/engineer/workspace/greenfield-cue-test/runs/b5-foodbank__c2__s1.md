# Volunteer shift sign-up: design recommendation

## Short version

Don't write custom software first. What you describe (see shifts, sign up, drop out, the coordinator sees the roster and hears when a shift is short) is what many existing tools already do. Your hardest requirement isn't a feature: it's that the thing keeps running after you stop looking after it. Software you write yourself is the option most likely to fail that, because when you leave, nobody can fix it.

So go in this order and stop at the first one that works:

1. An existing volunteer sign-up service on a free or nonprofit plan.
2. A shared Google Sheet with built-in change notifications and a short script for the short-staffed alert.
3. A small Python web app, only if 1 and 2 both fail on a requirement you can name.

## What the scale tells us

Forty volunteers means a few dozen sign-ups a week. Any option handles that, so performance and architecture need no decisions. A day of downtime costs little: the coordinator falls back to email, as now. The real risks are a short shift nobody notices, a drop-out that never reaches the coordinator, and the system quietly stopping months after you've moved on, with nobody who knows how to restart it.

## Option 1: an existing sign-up service (try first)

Tools such as SignUpGenius or SignUp.com are built for this: the organizer posts shifts with a number of spots, volunteers sign up from a link on their phone, and most send automatic reminders, which also cuts no-shows. Free plans change, so test rather than trust me or the marketing page. Run one real week of shifts through it alongside the usual email and check:

- Can a volunteer drop out themselves, and does the coordinator find out?
- Can the coordinator sign up someone who phoned instead?
- Is there a short-staffed alert? If not, is a dashboard she checks each Monday enough? With 40 people it may be.
- Does it fit in $10 a month, and are the free plan's ads tolerable?

The coordinator, or a food-bank-owned email account, should create and own the account, not you.

## Option 2: a shared Google Sheet

If no service fits, stay close to what the coordinator already uses. One row per shift: date, time, minimum needed, and a few slot cells. Volunteers type their name into an empty slot and delete it to drop out.

- Sheets' built-in notification settings can email the coordinator whenever the sheet changes, so drop-outs reach her with no code.
- Conditional formatting can turn a row red when filled slots fall below the minimum. Also no code.
- For an emailed heads-up, add a short Apps Script on a daily timer (about 30 lines; it's JavaScript, not Python): for each shift in the next three days with fewer names than its minimum, email the coordinator.

The weaknesses: anyone with the edit link can change anyone's entry (version history undoes mistakes, which is enough among 40 known people), and it's clumsy on a phone.

Watch out: an Apps Script timer runs as the account that created it. If that's your personal account and you later lose access or delete the script, the alerts stop and nobody at the food bank is told. Create the sheet and script under an account the food bank owns. If you need one, Google for Nonprofits offers free Workspace accounts to eligible organizations.

## Option 3: a small Python app (only if needed)

Build this only for a requirement the first two can't meet, such as text-message alerts, shifts that need a qualified driver, or a link to another system the food bank runs. If you do:

- Django with SQLite. Its built-in admin gives the coordinator a management screen without you writing one. Three tables: Volunteer, Shift (time, minimum, capacity), Signup (volunteer, shift, cancelled-at), with at most one active sign-up per volunteer per shift.
- No passwords. Email each volunteer a personal login link; otherwise password resets become the coordinator's job.
- Host on PythonAnywhere's cheapest paid plan (around $5 a month; check the current price). Avoid free tiers that must be renewed by hand every few months, because that chore gets forgotten once you leave.
- A daily scheduled job runs the short-staffed check and sends mail through the food bank's own email account.
- Copy the database file nightly somewhere the coordinator can reach.

Apps like this usually die from an expired card on the hosting account, a changed email password, or the host retiring an old Python version, rather than from bugs. Those are account problems; see Ownership below.

## Decide or watch out for, whichever option

- **Ownership.** Every account (tool, Google, hosting, email) belongs to the food bank, with logins kept where the coordinator and one board member can find them. This matters more than which option you pick.
- **What "short" means.** Set a minimum per shift and decide when the alert fires, say three days ahead and again on any later drop-out. Otherwise it nags or comes too late.
- **Personal data.** Keep names, emails, maybe phone numbers, and nothing else. If minors volunteer, check the food bank's policy before storing their details.
- **People who won't use the link.** Some volunteers will keep phoning. The coordinator must be able to enter sign-ups for them, or the roster and reality drift apart.
- **A one-page handover note:** what it is, which account owns it, what to do if it stops.

## Assumptions and open questions

- I've assumed a regular weekly pattern of roughly 5–15 shifts with no special skills. If some shifts need a driver or a food-safety certificate, that pushes toward Option 3.
- I've assumed volunteers have email and most have smartphones.
- Does the food bank already have an organizational Google account? That settles who owns Option 2.
