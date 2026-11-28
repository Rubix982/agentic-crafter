# Volunteer shift sign-ups

## Recommendation

Don't write an app first. Set up an existing volunteer sign-up service under an account the food bank owns, run it alongside the weekly email for a month, and write code only for what it can't do. If something does need code, put it in a Google Sheet with a small Apps Script owned by that same account, rather than a Python web app you host.

The reason is your last sentence. "Keep working if I step away" outweighs the other requirements, and it is the one custom software meets worst. An app you write and host breaks when a free tier ends, the card on file expires, a dependency needs updating, or email delivery stops, and you're the only person who can fix any of that. A hosted sign-up service is maintained by its vendor, and the coordinator can run it without you.

## Why an existing tool fits

Your requirements are the standard feature set of tools like SignUpGenius or SignUp.com:

- volunteers see upcoming shifts on a shared link
- they sign up or drop out, usually without making a password
- the coordinator sees a roster per shift, usually exportable to CSV
- **short-staffed alerts are the feature to check.** Reminders to volunteers are common; an alert to the organizer when a slot is under-filled is less so, and may be a paid feature.

At 40 volunteers you should fit a free or cheap tier, but check current pricing; I'm not sure what each tier includes today.

To choose, pick two candidates and have the coordinator set up one real week of shifts in each. Go with whichever she finds easier. She is the one who will run it after you leave.

## If you need to build something

Build only for a gap the trial actually showed. The likely gap is the short-staffed alert, and the smallest fix is:

- a Google Sheet with one row per shift (date, time, role, minimum needed, number signed up), filled from the tool's export or a Google Form
- an Apps Script on a daily timer that emails the coordinator every shift in the next three days that is below its minimum

That's a few dozen lines, costs nothing, and runs on Google's servers inside a file the coordinator can open. It's JavaScript rather than Python, but at this size that matters little. One trap: the script's timer belongs to whoever created it, so create it while logged in as the food bank account, not your own, or it stops when your account does.

If you later want a full custom app, I'd use Django, because its built-in admin gives the coordinator an editing screen for free: three tables (Shift, Volunteer, Signup), log-in by an emailed link instead of passwords, and a daily job for the alert. It would fit a small paid host within $10 a month. But it adds a host, an email-sending service and a domain, each an account someone must keep paid and working. Go there only if the existing tools fail for a reason you can name.

## Decisions to make first

1. **Who owns the accounts.** Everything sits under a food bank email address, with the coordinator and one other person (say, a board member) as admins, and any bill on the food bank's card. This matters more than which tool you pick.
2. **What "short-staffed" means.** A minimum per shift, and a rule for when to alert. I'd suggest a morning email covering the next three days, plus an immediate notice when someone cancels within 24 hours of their shift. Without a rule, the alert is either noise or silent.
3. **Regulars.** Many of your 40 probably come at the same time every week. Re-signing weekly is friction that can kill adoption, so check for recurring sign-ups, or have the coordinator pre-fill regulars.
4. **People who won't use it.** Some will keep replying by email or phone. The coordinator needs to be able to add them herself, so the roster stays the only list.
5. **What volunteers see about each other.** First names on a shift are useful; phone numbers and emails usually aren't. Decide before loading the contact list.

## Watch out for

- **Free tiers change.** Export the roster and volunteer list to CSV every month or so, so a pricing change is an inconvenience rather than a loss.
- **Running two systems.** If the coordinator keeps the spreadsheet as well, the tool hasn't replaced anything. Run both for three or four weeks, then stop the weekly email on a set date.
- **Handover.** Write one page for the coordinator, not for a programmer: where the tool lives, who holds the login, how to add a shift, and what to do if the alert email stops arriving.

## Open questions (assumed for now)

- Does the food bank have a Google or Microsoft account? I've assumed you can create one; Google has a free Workspace program for eligible nonprofits.
- Do shifts have roles with different minimums (driver, intake, warehouse)? I've assumed so; most tools treat those as separate slots.
- Do you need to track volunteer hours, for student or court-ordered service or grant reports? That would change which tool you pick.
- Does the coordinator want this? I've assumed yes. If she'd rather keep email, start with her, not the software.
