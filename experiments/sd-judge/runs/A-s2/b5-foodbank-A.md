**Short answer: don't build it. Set up an existing tool instead.**

Your hardest requirement isn't any feature. It's "keeps working if I step away." Custom software with one developer and no budget almost always fails that test. Someone has to apply security updates, renew the domain, fix login problems and answer "why didn't I get my reminder?" If that someone is only you, the system dies when you leave, and the coordinator goes back to the spreadsheet at a bad moment.

**Option 1 (recommended): an existing volunteer sign-up tool**

Services like SignUpGenius or SignUp.com already do this: a list of shifts, sign-up and cancellation by volunteers themselves, automatic reminders and a coordinator view. Some have free or low-cost plans and nonprofit discounts. Check current pricing yourself.

Have the coordinator try two or three of them, not you. Judge them on:
- Can volunteers sign up **without creating an account or password**? This matters most for getting people to use it.
- Repeating shifts with a minimum and maximum number of people?
- Automatic reminders to volunteers?
- Some way to spot shifts that are short?
- Can the coordinator add people by hand, for volunteers who will keep emailing?
- Can you export the data as a CSV file, so you're never locked in?

**For the short-staffed alert, try a habit before code**

If no tool alerts on short shifts, the cheapest fix is a recurring calendar reminder for the coordinator: "Tuesday morning: check this week's shifts." It needs no upkeep. Only automate it if that actually doesn't work.

**Option 2 (fallback): Google Sheets, Forms and Apps Script**

Build on tools the coordinator already knows. Google offers a free Workspace plan for nonprofits.
- One spreadsheet row per shift: date, time, role, minimum needed, names.
- Volunteers sign up through a Google Form or a shared view of the sheet.
- One short Apps Script set to run daily: for shifts in the next three days with fewer people than the minimum, email the coordinator. It's roughly 40 lines, runs on Google's servers, and needs no hosting.

The main advantage is that it fails safely. If the script breaks, the spreadsheet still works, and you're back to today's process rather than having nothing. The weak spot is dropping out, since editing a shared sheet is fiddly and easy to get wrong. That's why Option 1 usually wins.

**What to avoid: a custom Python web app (Flask or Django)**

It looks like the fun option, but count the hidden work: paying for hosting, secure connections, logins and password resets, getting emails delivered reliably, keeping volunteers' personal data secure, backups, and yearly Python and library upgrades. That's an ongoing job, not a one-time project, and 40 users don't justify it.

**Making it survive your departure (more important than which tool you pick)**
- **The food bank owns the accounts.** Sign up with a shared food bank email address, never your personal one. Make the coordinator and one board member admins.
- **Pay with the food bank's card,** not yours.
- **Write a one-page guide** in a shared folder: which tool, where the login is, how to add a shift, how to add a volunteer by hand, who pays the bill.
- **Export the data as a CSV every month** into the shared folder, so the history survives even if the tool disappears.
- If you write any script, add a comment at the top saying what it does and that it's safe to turn off.

**Rollout**

Run the new system alongside the weekly email for 3–4 weeks. Keep sending the email, but replace "reply to sign up" with a link. A few volunteers will never use it, so let the coordinator add them by hand instead of forcing them. Judge success by whether the coordinator spends less time on scheduling, not by whether every volunteer adopts it.

As the only coder, your most useful work here is choosing the tool, setting it up and documenting it, not programming. For this situation, the best system is the one with the least code to maintain.