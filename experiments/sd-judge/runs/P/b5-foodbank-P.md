## Main design decisions and trade-offs

**1. Build, configure, or use an existing tool?**
- **Existing signup service** (SignUpGenius, SignUp.com): no code, polished and works on phones. But free plans have ads and limits, and their alerts may not match what you want.
- **Google Sheet plus a small script**: free, the coordinator already works in spreadsheets, and almost anyone can maintain it. It's less polished and harder to lock down.
- **Your own Python web app**: does exactly what you want. But you'd be on the hook for hosting, updates, security and password resets indefinitely.

**2. Where the data lives**
- **Spreadsheet**: people who don't code can see and fix it, and it keeps a version history. Someone could accidentally break its layout.
- **Database**: more reliable, but only a coder can see into it or fix it. Once you leave, that's nobody.

**3. How volunteers identify themselves**
- **No login, just type your name**: nothing in the way, but anyone can delete anyone. That's acceptable for 40 people who know each other.
- **Accounts or emailed login links**: you know who did what. But extra steps mean fewer people use it, and you're responsible for fixing login problems.

**4. Alerts**
- **An email every time someone drops out**: fast, but noisy.
- **One daily check of the next few days**: one predictable email. A last-minute dropout might not be flagged for a few hours.
- **Email or text messages**: texts cost money and need a paid provider account.

**5. Who owns it**
- **Personal accounts**: easy now, but nobody can get in after you leave.
- **A food-bank account with two admins**: a bit more setup, but it survives people leaving.

## Recommendation

You have one part-time coder, almost no budget, and it has to keep working without you. That makes easy upkeep more important than features, so choose the option with the least custom code.

**Step 1: Try an existing tool for a month.** Put next month's shifts into SignUpGenius or SignUp.com, and check their current free-plan limits first. If volunteers and the coordinator are happy, stop there. No code at all is the easiest thing to hand over.

**Step 2: If that doesn't fit, use a Google Sheet with a small script.**
- **Layout:** one row per shift, with columns for Date, Time, Role, Minimum needed, and Slot 1 through Slot 6.
- **Signing up:** volunteers open a shared link and type their name in an empty slot. To drop out, they delete it. Lock the first four columns so only the coordinator can change shift details.
- **Seeing gaps:** a color rule (for example, `=COUNTA($E2:$J2)<$D2`) turns a row red when it's short, so the coordinator spots gaps at a glance.
- **Alerts:** a script of about 30 lines runs once a day. It looks at shifts in the next three days and emails the coordinator a list of any that are short. It's written in Google Apps Script, which is JavaScript, but some Python is enough background for a script this small. It runs on Google's servers, so there's nothing to host, update or pay for.
- **Mistakes:** the sheet's version history can undo accidental deletions.

**Avoid building your own Python app for now.** You'd be responsible for hosting and for free plans that disappear (Heroku dropped its free plan in 2022). You'd also handle software updates, login security, and fixing it at 7 a.m. on a Saturday. Once you step away, it stops getting maintained. Only reconsider if you outgrow the sheet, for example with several locations or hundreds of volunteers.

**Making sure it outlasts you**
- Create everything under a food-bank Google account, not your personal one. Make the coordinator and one other person co-owners.
- Add a "README" tab to the sheet explaining how to add shifts, how to change the minimum, and what the script does.
- Keep the script short and commented. Put the alert threshold and the recipient's email in sheet cells rather than in the code, so someone who doesn't code can change them.

**Cost:** $0. **Upkeep:** close to none. And the system no longer depends on you.