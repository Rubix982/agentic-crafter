**Bottom line:** don't put real patient data into the app next week until someone who knows security has checked it and the contracts are signed. If the clinics wait two weeks, you probably won't lose them. If patient data leaks, you will.

**Why.** Symptoms plus insurance details is health data. The thing you can't check yourself is who else can read it. The company brain's card on knowing your limits says AI builders let you build much more than you can judge, and security gives you no warning until someone breaks in. Two public cases match your setup:
- **Moltbook (Jan–Feb 2026):** the founder wrote no code. A security firm found the database key in the page's JavaScript with row-level security switched off, so anyone could read and change the whole database.
- **Lovable (published May 2025):** apps it generated had weak row-level security and anyone could read or change the data. Lovable disputes the finding and says each customer must protect their own data. Either way, that job falls to you.

These are two disclosures, not a survey, but they involve the same kind of tools you used.

**Before go-live:**
1. **Pay for an outside review this week.** A few hours with an engineer who knows Supabase. They should confirm:
   - row-level security is on for every table;
   - the admin ("service role") key is not in the browser;
   - file storage is private;
   - someone who isn't logged in sees nothing;
   - staff at Clinic A cannot see Clinic B's patients;
   - patients cannot see each other's records.
2. **Get the legal side right.** In the US this falls under HIPAA, the health-privacy law. The clinics are directly covered, and you count as their "business associate". That means:
   - Sign a business associate agreement (BAA), a contract required for anyone handling patient data, with each clinic.
   - Get a BAA from every service that touches the data: Supabase (only on a paid plan with its HIPAA add-on; check their current terms), your host, your email provider, and any AI model the app calls. If a service won't sign, don't send it patient data.
   - Outside the US, health data gets stricter treatment under GDPR and similar laws.
   - An hour with a health-privacy lawyer is cheap.
3. **Cover the basics:**
   - two-factor login for clinic staff;
   - backups switched on, and one restore actually tested;
   - access logs;
   - a one-page plan for a breach: who you tell, and by when.
   - Never paste real patient records into the AI builder's chat while you're fixing bugs.
4. **Collect only what intake needs.** A field you don't store can't leak.
5. **Run it as a pilot.** Start with one clinic, put the pilot terms in writing, and keep a paper form as a fallback.

**How I'd present this to the clinics:** doctors are cautious buyers who want to hear from people like them before they sign up (Crossing the Chasm, p. 26). That makes these two clinics your first references. My own reading, not the book's: a leak during the pilot would turn your best references into the reason others say no. Tell them you're having an independent security and compliance check done before you handle patient data. It's a short delay, and it helps you sell to the clinics that come after them.