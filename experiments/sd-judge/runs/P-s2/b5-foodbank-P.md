## Main design decisions and trade-offs

**1. Build or buy**
- **Free sign-up service** (SignUpGenius, SignUp.com, etc.): no code to write, someone else maintains it, and volunteers may already know it. In exchange you accept its limits and ads, and some features may cost money.
- **Google Forms/Sheets plus a script**: free and familiar to the coordinator. But dropping out of a shift is awkward in a form, and a script nobody watches tends to break quietly.
- **Your own Python app**: does exactly what you want, but it makes you a permanent dependency. That conflicts with your "keeps working if I step away" requirement.

**2. How volunteers identify themselves**
- **Accounts with passwords**: you know who did what, but there's more friction and the coordinator ends up handling password resets.
- **Emailed login links or a personal link per volunteer**: easy to use and still identifies people.
- **No login, just type your name**: simplest, and fine for 40 people who trust each other. The catch is that anyone can remove anyone.

**3. Alerts**
- **Email** is free and everyone has it. **Text messages** get faster replies for last-minute gaps, but they cost money and add another vendor.
- **Alert on every drop-out or check on a schedule**: a scheduled check (e.g., "shifts in the next 72 hours below minimum") sends fewer, more useful alerts.

**4. Who owns the accounts and data**
- Accounts in your personal name quietly make you a single point of failure.
- Hosting it yourself means paying for and updating a server. With a free service you pay nothing, but you need to be able to export your data (e.g., to a CSV file).

**5. How shifts are set up**
- Repeating weekly shifts save the coordinator work compared with creating each one by hand.
- Each shift needs a minimum headcount, or "short-staffed" means nothing.

## Recommendation

Don't write code at first. Your hardest requirement isn't any feature, it's the system surviving without you. Every line you write is something someone else will have to inherit.

1. **Try a free sign-up service for a month.** Choose one where:
   - volunteers can cancel on their own
   - each shift has a set number of slots
   - reminders go out automatically
   - you can export your data
   
   Also check whether alerts about unfilled shifts are included for free. Plans change, so confirm this before you choose. For two weeks, run it alongside the weekly email.
2. **Make an organisation email address own it** (e.g., volunteers@yourfoodbank.org). Make the coordinator and one other person admins, not you.
3. **Handle short-staffing with a routine first.** If the tool can't send alerts, the coordinator checks the dashboard at a set time (say, Tuesday for the weekend). Only automate this if the routine actually becomes a burden.
4. **Write a one-page guide** covering where the system lives, who the admins are, how to add shifts and how to export data.

**If no service fits**, build the smallest thing that does the job:
- **Django on PythonAnywhere's paid tier (about $5/month)**: managed hosting, so there's no server to maintain, and it's all Python.
- **SQLite database plus Django's built-in admin pages**: the coordinator gets a "who's coming" view without you building one.
- **Login by emailed link**: no passwords for anyone to forget.
- **One daily scheduled job**: emails the coordinator about any shift in the next 72 hours that's below its minimum.
- **Code in a GitHub repo owned by the organisation**, with a README a stranger could follow.
- **A nightly export to the organisation's Google Drive**, so the data survives even if the app doesn't.

Expect custom code to slowly go stale as libraries and hosting change. Plan for a few hours of upkeep a year, or plan to move to a service later.

**In short:** use a free service, make sure the organisation owns the accounts, keep the routine simple, and only write code for a gap you've actually run into.