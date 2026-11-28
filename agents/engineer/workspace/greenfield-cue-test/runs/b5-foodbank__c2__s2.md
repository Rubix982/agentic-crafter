# Volunteer shift sign-up: design recommendation

## Short version

This is a small, low-stakes system that any cheap machine could run: about 40 volunteers, one coordinator, a few dozen shifts a month. What shapes the design is that it must keep running after you stop looking after it. That points toward as little custom code as possible.

My recommendation, in order:

1. **Try an existing free sign-up tool first** (SignUpGenius, SignUp.com or similar) for one month, alongside the weekly email. These tools keep working without a programmer. Check their current free-tier limits; I'm not certain what each includes today.
2. **If the food bank has Google Workspace** (free for many nonprofits), a Sheet plus Form, or a little Apps Script, is a middle option that keeps the coordinator in a tool she knows.
3. **Build a small Django app** only if you can name what the existing tools get wrong for you, such as a short-staffed rule or shift structure they can't express.

Nothing in the description is unique to your food bank, so I don't see a part that clearly justifies custom software yet. The rest assumes you've checked and still want to build.

## If you build it

**Shape:** one Django program, one SQLite file, one hosted machine. No separate frontend, no Docker, no queue. Django earns its place through the built-in admin: the coordinator gets screens to create shifts, see sign-ups and edit volunteers without you writing them.

**Hosting:** a managed Python host such as PythonAnywhere, which runs the app, holds the SQLite file and has scheduled tasks. A paid tier is around $5/month; check what the free tier allows for email. Avoid a bare VPS: nobody will patch it after you leave.

**Data model:**
- Volunteer: name, email, optional phone, login token.
- Shift: date, start and end time, task, minimum needed, maximum allowed.
- Signup: volunteer, shift, signed-up time, cancelled time.
- ShiftTemplate: "Tuesdays 9–12, sorting, need 6". A weekly job creates the next four weeks of shifts from these.

**Rules that must never break:** a shift never goes over its maximum, and a volunteer can't hold two sign-ups for the same shift. Enforce both in the database (a unique constraint on volunteer and shift, and the capacity check inside a transaction), so two people taking the last spot at once can't both get it. Minimums, warning windows and drop-out deadlines are policy the coordinator should be able to change.

**Login:** volunteers shouldn't need passwords. Give each a personal link containing a long random token, plus an "email me my link" button for when they lose it. A stolen link only lets someone sign that volunteer up or out, which is acceptable here. The coordinator uses the admin with a real password. Put permission checks in the views and deny by default.

**Short-staffed alert:** a daily scheduled task finds shifts in the next three days (an assumption) that are below their minimum and sends the coordinator one summary email. Send it every day, including "all shifts covered", so silence means the system is down. Also email her immediately when someone drops out of a shift less than 48 hours away. Her shift list should mark short shifts too, so email isn't the only signal.

**Volunteer reminders** the day before come cheaply from the same daily job and are likely to reduce no-shows. Add them in the second round.

## Making it survive you leaving

This is where the project is most likely to fail.

- **Accounts belong to the food bank**: hosting, email service, code repository. Use an organisation email address and the organisation's card.
- **A one-page README for a non-programmer**: where it runs, how to log in, how to download the data, who to ask. A second section for the next programmer: deploying and updating Django.
- **Few dependencies**: Django's long-term-support release and as little else as possible.
- **A CSV export button** for upcoming shifts and sign-ups. If the app dies, the coordinator goes back to email and a spreadsheet with current data. Test that fallback once.
- **Backups**: a nightly copy of the SQLite file stored off the host. A lost day of sign-ups can be recovered by asking people.
- **The update problem**: Django needs a version bump every couple of years to stay supported. If nobody will do that, the existing tools are the better choice.

## Personal data

Store name, email and optionally phone, nothing more. Never put information about food bank clients in this system. Remove volunteers who leave, or on request.

## First slice

The coordinator creates a shift in the admin, a volunteer opens their link, sees upcoming shifts and signs up, and the coordinator sees who's coming. Deploy that to the real host in the first week, try it with five volunteers and keep the weekly email running in parallel. Then add drop-out, then the short-staffed email, then templates and reminders. Retire the email once the coordinator has relied on the app alone for a month.

Write a few tests through the real views (sign up, full shift refused, drop out, short-staffed query). Deploy by pulling from git on the host, so rolling back means checking out the previous commit. Keep secrets in environment variables.

## Assumptions and open questions

- Every volunteer has email and can open a link on a phone. If some can't, the coordinator signs them up through the admin.
- Shifts have a maximum as well as a minimum.
- No roles or certifications (driver, forklift) in the first version. If some shifts need specific people, the model changes.
- Who owns this after you? Name that person before launch, not after.
