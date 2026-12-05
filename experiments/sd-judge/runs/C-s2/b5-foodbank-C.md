**Short answer: don't write code. Use a hosted sign-up tool, and have the food bank own it.**

Your shifts don't need anything special, so custom software doesn't earn its keep. And "keeps working if I step away" is exactly where custom code fails. Someone has to keep paying for hosting, update the code and fix it when it breaks. A hosted product takes that on.

**Options**
- **SignUpGenius:** free with ads; paid plans cost roughly $10–15 a month.
- **SignUp.com:** has a free basic tier.
- **A Google Sheet with a small script:** free. This is the fallback below.

Prices change, so check current ones and ask about nonprofit discounts.

**Choose with a two-week trial** using next month's real shifts. The coordinator should run the trial, not you. A tool passes if:
1. A volunteer can sign up and drop out from a phone without creating a password.
2. The coordinator can see who's on each shift and print or export the list.
3. Volunteers get an automatic reminder before their shift.
4. She can see unfilled slots at a glance, ideally with an automatic alert.
5. She can add names for volunteers who would rather phone her.

Before the trial, watch one weekly cycle with the coordinator. Agree what "short-staffed" means (for example, fewer than N people three days out). Find out what she does about it; she probably phones regulars. That tells you how early the warning has to come.

**If no product has the alert: the smallest build**
If she can't simply check open slots twice a week, make a Google Sheet the whole system:
- **One row per shift:** date, start time in the food bank's local time (not converted to UTC), minimum needed, and volunteer names. Volunteers add or delete their own name, and version history undoes mistakes.
- **A short Google Apps Script** (about 40 lines) runs every morning at an odd time like 07:10. It emails the coordinator about any shift in the next three days that is below its minimum.
- **Turn on the trigger's failure notifications.** They go to the account that owns the script, so a broken script emails someone instead of failing silently.

Apps Script is JavaScript, not Python. But there's no server, no logins, no libraries to update and nothing to renew. Avoid the Python options that quietly stop after you leave:
- A scheduled GitHub Actions workflow in a public repository is switched off after 60 days with no activity in the repository.
- A free PythonAnywhere web app has to be extended by hand every three months.

**Making it outlive you** (this matters more than which tool you pick)
- **Create a food-bank account** (e.g. volunteers@yourfoodbank) that owns the tool, the sheet and the script. Your personal account should own nothing.
- **Give two people access:** the coordinator and one board member.
- **Turn on two-step verification with an authenticator app**, not text messages, because phone numbers can be stolen. Print the backup codes and keep them at the food bank.
- **Write a one-page note** in the same folder: where everything lives, how to add a month of shifts, and who to ask for help.
- **Export the roster to a spreadsheet file once a month** as a backup.

**Data:** store only volunteers' names, emails and phone numbers. Keep anything about the food bank's clients out of this system.

**Open questions**
- What is the minimum per shift, and how much warning does the coordinator need?
- Do any regulars lack email or a smartphone?
- Are you in the EU or UK? If so, check the vendor's data-processing terms.

Sources: Evans, *Domain-Driven Design*, ch. 15, p. 353; Dotson, *Practical Cloud Security*, p. 30; GitHub Docs on scheduled workflows; Skeet, "Storing UTC is not a silver bullet" (2019).