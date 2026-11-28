# Volunteer shift sign-up: design recommendation

## In short

Scale is not a concern: 40 volunteers would fit on the smallest server anyone sells. The demanding requirement is that it keeps working after you stop looking after it. That shapes most of what follows: one Python program, one database file, one hosted machine, and every account owned by the food bank rather than by you.

## First, check whether you need to build anything

Nothing here is special to your food bank. Free sign-up-sheet services (SignUpGenius is the best known) already let people see slots, sign up, cancel and get reminders, and nobody has to maintain them. Set one up with the coordinator and try it for a month of real shifts. Check two things I'm not sure of: whether the free tier gives her a short-staffed alert, and whether you accept its ads and how it handles volunteers' contact details.

Build your own only if that trial fails on something she cares about. The rest assumes it did.

## What I would build

**Django, SQLite, and PythonAnywhere's cheapest paid plan (about $5/month when I last checked).** Django's built-in admin gives the coordinator screens to create shifts, see who's coming, and add or remove people, so you mainly build the volunteer side. SQLite is a single file and ample at this size. PythonAnywhere handles the server, OS patches and HTTPS. As far as I know its free plan needs manual renewal every few months and restricts outbound connections, which is wrong for something meant to run unattended; check the current terms. Use a Django LTS release so security fixes keep coming for about three years without a major upgrade.

**Data.** Three tables: Volunteer (name, email, optional phone, secret token), Shift (date, times, role, minimum and maximum people), Signup (volunteer, shift, when). A unique constraint on (volunteer, shift) stops a double-click creating two sign-ups. Keep each shift's minimum as data she edits, since "short-staffed" probably means a different number for a weekday sort than for a Saturday distribution. I wouldn't lock against two people taking the last place at the same instant. With 40 people it will be rare, and the cost is one extra volunteer.

Store nothing about volunteers beyond those fields, and keep anything about food bank clients out of this system entirely. When a volunteer leaves, delete their record rather than marking it inactive.

**Volunteer login without passwords.** Forty passwords would make the coordinator the password-reset desk. Instead, email each volunteer a personal link containing their token. It opens their upcoming shifts with Sign up and Drop out buttons. A forwarded link lets someone sign a friend up or out, which is low harm and visible to her, and she can regenerate a token from the admin. Only her admin login, with a real password, shows everyone's contact details.

**The heads-up.** A scheduled job emails her once a day: each shift in the next 7 days, how many are signed up, and which are below minimum. Send it even when everything is fine, so a missing email tells her the system is broken without any monitoring. Also email her immediately when someone drops a shift less than 48 hours away, which is the case she would otherwise learn about too late.

**Email is the one outside dependency.** Send through the food bank's own account (Gmail with an app password works) or the free tier of a transactional email service. Give every send a timeout, and never let a failed email undo a sign-up or drop-out. The database is the official record; email only nudges.

## Making it outlive your involvement

- Hosting, code repository and email account in the food bank's name, paid with its card, with logins stored where the coordinator and one board member can reach them. Turn on two-factor login for all three, since they are the accounts worth stealing.
- Once a week, attach a CSV of volunteers and upcoming sign-ups to her digest. If the app dies, she goes back to a spreadsheet with current data and needs nobody's help. This is also your backup.
- A one-page README: how to deploy a change, how to rotate the email password, what renews when.
- No dependencies beyond Django. Every extra package is something a successor has to update.

## Build order

1. On day one, deploy a page listing shifts from the database to the real host, so hosting problems surface before anything depends on it.
2. Personal links, sign up, drop out.
3. The daily digest and the late-drop alert.
4. A weekly email to volunteers listing open shifts with their link, replacing her manual email.
5. A "copy last week's shifts" admin action, if the pattern repeats weekly.

Test through the real URLs with Django's test client: sign up, drop out, double sign-up refused, digest flags a short shift. Pass today's date into the digest function so tests can control it. Run the first month alongside the spreadsheet before retiring it.

## Not needed yet

Caching, queues, extra servers, a separate front end, a mobile app, a deployment pipeline. SMS costs money per message, so leave it out unless volunteers ignore email. If the site is down for a day, her old weekly email still works.

## Open questions for the coordinator

- Does every volunteer use email? She can sign up those who don't from the admin.
- Do regulars have standing weekly slots? If so, "every Tuesday" sign-ups may matter more than one-off ones.
- What is the minimum for each kind of shift, and how far ahead are shifts posted?
- Will a backup coordinator need access?
- Does anyone need hours recorded, for school or court-ordered service? Don't build that until someone asks.
