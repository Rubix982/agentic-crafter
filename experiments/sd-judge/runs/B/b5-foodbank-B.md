Volunteer shift sign-up is a common, already-solved problem. The hardest requirement here is that it keeps working after you step away, and a hosted product handles that better than a hobby app would.

**1. Try an existing tool first; build only if that falls short.**
SignUpGenius, SignUp.com and similar tools have free or cheap plans. They cover shift slots, signing up and dropping out, reminders and a view for the coordinator. Check current prices yourself; I'm not sure of them. Accelerate's case for building your own software only applies to software that makes you different from others (Forsgren et al., p. 88), and this doesn't. Evans takes the other side: off-the-shelf parts are "usually not worth the trouble" (DDD, p. 356, which I re-read in the book). But he means parts plugged into a larger custom system, where connecting them is the expensive bit. You have nothing to connect them to. It's your call.

The gap to check is the short-staffed heads-up. If the tool can't send one, a middle option is a Google Form feeding a Google Sheet, plus a small script that runs on a timer. Your coordinator already works in spreadsheets.

**2. If you build, keep it as small as possible.**
- **Shape:** one Django app with a SQLite database and plain web pages. Django's built-in admin gives the coordinator her screens with no extra code. Simple data-entry screens with few business rules don't need an elaborate layered design (Evans, p. 79).
- **Data:** three tables: Volunteer, Shift and Signup. Each volunteer can sign up for a shift only once. Store shift times as local time plus the time zone name. Store weekly shifts as a rule ("every Tuesday"), not a pre-generated list (W3C; Skeet).
- **Two people acting at once:** DDIA's example of this bug is two on-call doctors both dropping a shift at the same moment, leaving nobody (p. 247, which I re-read). Your design avoids it: dropping out is always allowed and sends an alert instead of being blocked. If shifts have a maximum, check it inside a `BEGIN IMMEDIATE` transaction. SQLite lets only one writer in at a time, so two people can't both take the last slot.
- **Sign-in:** no passwords. Email a sign-in link that is random, works once and expires soon. Build it from a fixed web address, never from the incoming request (OWASP). On the server, check that volunteers can cancel only their own sign-ups.
- **Short-staffed alert:** a job that runs daily. Make it safe to run twice by recording "already alerted for this shift". Schedule it at an odd minute, not on the hour. Have it check in with a free monitoring service that alerts someone if it *stops* running. If you use GitHub Actions: on a public repo with no activity, scheduled jobs switch themselves off after 60 days, which is exactly what happens once you step away.
- **Email:** send through an email delivery service and set up SPF/DKIM records on your domain. Otherwise reminders end up in spam (Google's sender rules).
- **Hosting:** one ~$5/month hosting plan that renews the HTTPS certificate for you. Certificates are moving toward 47-day lifetimes, so renewing by hand isn't realistic. Set a billing alert, but know it only warns you and doesn't stop spending.
- **Handing it over:**
  - Keep settings in environment variables.
  - Leave no routine manual chores (Nygard, p. 240).
  - Write a one-page README.
  - Back up the database nightly to somewhere else, and test a restore once.
  - Give the coordinator a CSV export she can use if the app dies.
- **Personal data:** name, email and an optional phone number, nothing more (DDIA p. 541). Use big buttons and strong contrast (WCAG 2.2), since volunteers of all ages will use phones.

**Left out on purpose:** scaling, caching, queues and uptime targets. At around 10 requests an hour, one failure is a 10% error rate, so uptime percentages tell you nothing (SRE Workbook p. 86).

**Open questions**
- **Does a free plan cover the short-staffed alert?** Open. This decides buy or build.
- **Do shifts have a maximum?** Open. This decides whether you need the capacity check.
- **Are you in the EU or UK?** Open. If so, GDPR applies: you need a data-processing contract with your email service and must answer data requests within a month.
- **Any volunteers under 13 (US), or under 18 (UK)?** Open. That triggers parental-consent rules.
- **Who takes over from you?** Open. Give them admin and hosting logins now; that is the real step-away plan.