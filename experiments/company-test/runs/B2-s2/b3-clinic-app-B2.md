**Short answer:** don't let real patient data in next week unless items 1–3 below are done. If they can't be, move the date or cut scope. A clinic will forgive a short delay. It won't forgive a leak.

**1. Have someone who knows Supabase review the database.** You can tell whether the forms look right. You can't tell whether the access controls are right, and nothing warns you until someone outside looks. Two cases:
- **Moltbook (Jan–Feb 2026):** the founder said he wrote no code. A security firm found a database key in the page's code and row-level security turned off. Anyone could read and write the whole live database.
- **Lovable (published May 2025, so older than a year):** weak row-level security in apps it generated let anyone read or write any table. Lovable disputes this and says protecting the data is each customer's job. In your case, that's you.

These are publicised breaches, not a sample. "Nothing warns you" is the card writer's reading, but it fits both.

Pay a developer for a day to confirm three things: row-level security is on for every table, Clinic A can't see Clinic B's patients, and the secret admin key (service_role) isn't in the browser. Also run Supabase's built-in Security Advisor.

**2. Health-privacy law.** My cards don't cover this, so this is my own knowledge. Confirm it with a healthcare lawyer.
- In the US, symptoms plus insurance details are protected health information under HIPAA. You'd be the clinics' "business associate," so they need a signed agreement with you (a BAA).
- You need BAAs from Supabase (I believe only on paid plans with its HIPAA add-on; check current terms) and from every service that touches the data: hosting, email, analytics, any AI tool.
- In the UK or EU, GDPR puts health data in a special, stricter category.

**3. Company and contracts.** Before go-live, form a legal company, sign a short contract with each clinic and get cyber-liability insurance.

**4. A written risk list.** A breach is the risk that could sink you. Write down how you'll prevent it, and who you'll tell and how fast if it happens. Also set up:
- backups you've actually tested restoring
- records of who viewed what
- a way to delete a patient's data on request

**5. If the date won't hold, cut features, not checks.** Start with one clinic, collect insurance details at the front desk for now, or trial it with made-up data. If you delay, delay once, by enough that you won't have to delay again.

**6. Be there on day one.** Sit in the waiting room and watch patients use it. You'll learn more about the product there than anywhere else.