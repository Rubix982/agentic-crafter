I'd start by trying a free tool for a month. Write code only if that fails, and then build something small enough for a non-coder to keep running.

**1. Try a free tool for four weeks first**

What you've described (volunteers see shifts, sign up and drop out, the coordinator sees a roster) is what sign-up tools already do. SignUpGenius and SignUp.com both have free tiers with ads. SignUpGenius's paid plans start at roughly $10/month; dedicated volunteer platforms usually cost more than your budget. Your hardest requirement is that this keeps working after you leave, and a tool you don't run can't break when you step away.

Trial it with the coordinator for four weeks and check three things:
- **Recurring slots:** can a regular book the same weekly slot, not one date at a time?
- **Short-staffed warning:** does the coordinator hear about a short shift in time? If there's no automatic alert, a Monday look at the empty slots may be enough.
- **Export:** can you download volunteers and sign-ups as a spreadsheet file, so you could switch tools later?

Open the account under a food-bank email address, not your own.

**2. If the trial fails, build the smallest version**

- **Stack:** Django 5.2 LTS (supported until April 2028), SQLite, and PythonAnywhere's $5/month plan. Avoid the free plan: it switches the site off unless someone logs in every three months to extend it. That's exactly what will go wrong after you leave.
- **Data:** three tables:
  - Volunteer: name, email, optional phone, nothing more.
  - Shift: date, start, end, minimum needed, notes.
  - Signup: volunteer, shift, signed-up time, cancelled time. When someone drops out, mark the row cancelled instead of deleting it, so late drop-outs stay visible.
- **Coordinator:** uses Django's built-in admin screens, plus one "copy last week's shifts" button. Her weekly work should never involve code.
- **Volunteers:** no passwords. Each person gets a personal link with a long random token (`secrets.token_urlsafe(32)`). Treat that link like a password:
  - Build it from a fixed, configured web address.
  - Let the coordinator issue a new one.
  - On every sign-up or drop-out, check that the sign-up belongs to the link's owner, not just that the link is valid. Otherwise anyone can cancel someone else by changing a number in the address.
- **Don't enforce staffing rules in code.** Allow one person too many and never block a drop-out; show the counts and alert instead. A hard "at least 3 people" rule fails when two people drop out at the same moment: each sees 3, both succeed, and you're left with 1. Alerting avoids that, and you never turn a volunteer away.
- **Alerts:** a scheduled task emails the coordinator every morning (say 07:10) with the next 7 days, short shifts at the top. Send it every day, even when all shifts are covered. A job that never runs never reports an error, but she will notice a missing email. Also email her straight away when someone drops out within 48 hours and the shift falls short.
- **Backup:** email the coordinator the roster as a spreadsheet file every week. It's your backup, and if the app ever dies she can go back to her old spreadsheet with current data.

**3. Make it survive without you**

- Put the hosting, email and any domain under one shared food-bank account. Protect it with an authenticator app, not text messages. Give the recovery codes to the coordinator and one board member. Whoever controls that account controls everything.
- Write a one-page guide: how to restart the app, restore from backup, give a volunteer a new link, and renew the plan.
- Pin exact library versions and do one Django security update a year.

**Open questions**
- Do most regulars keep a fixed weekly slot? That narrows which tool fits.
- Do some shifts need particular roles, like a driver or key-holder?
- How much notice does the coordinator need to fill a gap? That sets the alert window.
- Would volunteers rather get texts? Each SMS costs money.

Sources: Kleppmann, *Designing Data-Intensive Applications*, p. 247 (simultaneous drop-outs); OWASP Authorization and Forgot Password cheat sheets; Dotson, *Practical Cloud Security*, p. 29.