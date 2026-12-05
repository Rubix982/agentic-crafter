# Don't build it. Set up an existing tool.

Your hardest constraint isn't the $10 budget or your Python level. It's that this has to keep working if you step away. Custom software with one developer fails that test. Someone has to patch it, keep the hosting bill paid, fix logins when email breaks and restore backups. A food bank coordinator can't do that. So the best architecture here is to write as little code as possible.

## Option 1 (recommended): a ready-made sign-up tool

Tools like SignUpGenius, SignUp.com or Ivolunteer already cover most of what you want:

- Volunteers see upcoming shifts and sign up or cancel themselves
- Automatic reminder emails go out to volunteers
- The coordinator sees who's signed up for each shift and can add people by hand
- Data exports to a spreadsheet file (CSV)

Most have free or low-cost tiers. Check current prices and nonprofit discounts, since they change. Ads on a free tier are usually fine. The one feature that might be missing is an automatic **short-staffed alert**. You can set how many people each shift needs, so empty spots show up at a glance. A pushed alert may need a paid tier or a small add-on (see below).

## Option 2: Google Forms + Sheets + a short script

Google Workspace is free for nonprofits. A Sheet lists the shifts, a Form handles sign-ups, and a script of about 50 lines runs daily. It emails the coordinator when a shift in the next 3 days is below its minimum. This is cheap and flexible, but dropping out is clunky, and the script is code someone has to understand. Use it only if no Option 1 tool fits.

## Option 3: a custom Python app (avoid)

You could build a Flask or Django app on a $5 host in a few weekends. Running it for years is the hard part: logins and password resets for 40 people, getting emails delivered, security updates, backups and billing. If it breaks after you leave, the food bank goes back to the weekly email.

## Filling the alert gap safely

Keep the core on a ready-made tool and treat the alert as an optional add-on. That could be a free Zapier/Make plan or a small scheduled script that reads the tool's export or API, if it has one. If the add-on breaks, nothing important stops working. The coordinator just checks the roster twice a week, which is still easier than today.

## Rules that matter more than which tool you pick

1. **The food bank owns the accounts.** Sign up with a shared address like volunteers@…, not your personal email. Store logins somewhere the board can reach.
2. **The coordinator chooses.** Give her a shortlist of two tools to trial. She's the daily user and the long-term owner. Your job is setup.
3. **Make sure you can leave.** Only pick a tool with spreadsheet export, so the data is never locked in.
4. **Protect privacy.** Check that volunteers can't see each other's emails or phone numbers.
5. **Write a one-page guide.** Cover adding shifts, changing minimums, signing someone up by hand and who pays the bill.
6. **Keep a backup route.** Some volunteers will never use a website. The coordinator should be able to sign them up for them.

## Rollout

Run a 3–4 week trial alongside the weekly email. Start with a few willing volunteers, then switch everyone over. Track one thing: does the coordinator spend less time chasing people? If yes, you're done.

**How to judge success:** a year from now, if you disappeared, the coordinator would barely notice. If a tool passes that test, it's the right one, however little code it took.