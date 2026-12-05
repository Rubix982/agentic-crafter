My advice is not to put real patient data into this app next week. First get it reviewed by someone qualified and get the contracts signed. If the date can't move, cut what the app collects. Don't skip the checks.

**Why.** The company brain has a card on this, called "circle of competence." Its main point is the card writer's own reading: AI builders remove the limit on what you can *build*, but not the limit on what you can *judge*. Access control gives you no warning when it's wrong. You find out from a breach or an outside review. Two cases:
- **Moltbook (Jan–Feb 2026):** The founder said he wrote no code. A database key sat in the page's JavaScript and Supabase's row-level security was off. A security firm, browsing as an ordinary user, could read and write the whole production database.
- **Lovable, CVE-2025-48757 (May 2025, so treat it as history):** Weak row-level security in Lovable-generated sites let anyone without a login read or write any table. Lovable disputes the record and says protecting the data is each customer's job. In your case, that job falls to you.

Both cases come from public security disclosures. Neither proves your app has a hole.

**Before go-live:**
1. **Pay for a security review** by an engineer who knows Supabase. They should confirm:
   - row-level security is on for every table
   - no admin key is exposed in the browser
   - one clinic can't see another clinic's patients
   - patients can't see each other's records
   - backups and access logs exist
2. **Check the law.** The cards don't cover health law, so this part is my own knowledge. In the US, symptoms plus insurance details are protected health information. That makes you a HIPAA "business associate." You need:
   - a business associate agreement (BAA) with each clinic
   - BAAs with every vendor that touches the data: Supabase (I understand it requires a paid plan and its HIPAA add-on, so confirm the current terms), the AI builder's hosting, email and analytics
   
   If a vendor won't sign, patient data can't go through it. In the UK or EU, this is special-category health data under GDPR. An hour with a health-privacy lawyer is cheap. Also collect only the fields the clinics actually need.
3. **Form a company before signing with the clinics**, so the liability isn't yours personally. Ask about cyber insurance.
4. **Write a one-page ranked risk list** (Sommerville's method). Include breach, data loss and an outage during clinic hours. For each one, note how you'll prevent it and what you'll do if it happens: paper forms as a fallback, and who you notify.

**If next week is fixed,** cut scope, as Clean Agile advises: "The schedule is primarily managed by manipulating scope." You could pilot without the insurance fields, or with test patients only, while the review and contracts catch up. The clinics carry the same legal risk you do, so a short, professional delay is more likely to build trust than lose it. Tell them now, not the day before launch.

I'm not your lawyer. Getting the app reviewed is the real safeguard, and these cards aren't legal advice.