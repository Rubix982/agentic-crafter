I'd advise against putting real patient data in next week unless the steps below are done. The app working isn't enough. Before go-live you need to settle the legal setup and the security.

**What the cards say.** The closest card is "circle of competence." *The Great Mental Models* warns that knowing the basics of a field you're new to gives "unwarranted confidence." Kahneman says feeling confident tells you little when feedback is slow, and security gives you no feedback until someone breaks in. Two public cases fit this:
- **Moltbook (Jan–Feb 2026):** the founder said he wrote no code. A security firm found a database key in the page's JavaScript with row-level security (the rules limiting which rows each user can see) turned off. Anyone could read and write the whole production database.
- **Lovable (published May 2025):** a public vulnerability record covered the same flaw in generated apps. Lovable disputes it and says each customer must protect their own app's data.

So the builder won't secure it for you. These are two cases picked from security news, not a sample.

**Before go-live:**

1. **Legal (assuming you're in the US).** Symptoms plus insurance details are protected health information under HIPAA, the US health privacy law. The clinics are bound by it, and you count as their "business associate." You need a signed business associate agreement (BAA) with each clinic. You also need one from every vendor that touches the data: Supabase (it offers this on paid plans; check the current terms), your hosting, email, and any AI feature. If the app builder hosts the app and won't sign one, move the hosting. In the EU or UK, GDPR treats health data as a special category, with similar duties.
2. **Outside review.** Pay a security engineer with healthcare experience for a few days. They should check row-level security on every table, look for secret keys in the front end, and check login and file storage. Then they should try to read another patient's record without logging in.
3. **Collect less.** Drop any field the pilot doesn't strictly need. Data you don't hold can't leak.
4. **Basics.** Two-factor login for clinic staff, backups you've actually restored, access logs, a written breach plan (HIPAA sets notification deadlines), cyber liability insurance, and a company (an LLC, say) so a claim doesn't land on you personally.
5. **Safety wording.** Put "This form is not monitored in real time. In an emergency, call 911" on the symptoms form.
6. **Keep real patient data out of the AI builder's chat** when you debug.

**On timing.** "Next week" is your own estimate, and Kahneman's planning fallacy says such plans sit near the best case. If the agreements and review aren't done, start with test data or keep paper as a backup for a week or two. Tell the clinics why. Medical buyers usually read careful data handling as a reason to trust you.

**Why it matters commercially.** These two clinics are your first references. *Crossing the Chasm* says cautious professional buyers want references from peers before they buy. One leak would lose those references and could bring legal claims.

Both cases fit the books' advice; that reading is the card writer's, but it matches the disclosures. I'm not a lawyer, so have a healthcare privacy lawyer check the agreements.