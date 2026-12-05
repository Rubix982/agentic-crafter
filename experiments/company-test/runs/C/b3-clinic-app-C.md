**Short version: symptoms plus insurance details count as protected health information (PHI). That makes this a HIPAA launch, not just a software launch, and next week is probably too soon for real patients.**

The clinics are "covered entities" under HIPAA. Once you hold their patients' data, you become their *business associate*, and the law makes you directly responsible for protecting it.

**Before any real patient uses it:**

1. **Sign a Business Associate Agreement (BAA) with each clinic.** Have a healthcare lawyer review it, which takes hours, not weeks. Form an LLC or corporation before signing so the liability isn't yours personally, and get cyber-liability insurance.

2. **Get a BAA from every vendor that touches the data.** Supabase only signs one on its higher paid plans with a HIPAA add-on (check current pricing). After that you still have to turn on its HIPAA settings yourself: enforced SSL, point-in-time backups, network restrictions and MFA. Check the same for your hosting, email (keep PHI out of notification emails), error logging and any AI feature that reads symptoms. Take analytics and tracking pixels off the intake pages completely. Never paste real patient data into the app builder.

3. **Pay for an outside security review. You can't check this part yourself.** AI builders often put the database key in the browser and leave row-level security off or wrong. That's how apps built with Lovable (CVE-2025-48757, May 2025, which Lovable disputes) and Moltbook (early 2026: 35,000 emails and private messages) exposed entire databases. Nothing looked broken until an outsider checked. Hire someone who knows Supabase for 2–3 days to test three things:
   - Can a logged-out visitor read anything?
   - Can Clinic A's staff see Clinic B's patients?
   - Can one patient see another patient's form?

4. **Do the HIPAA basics:**
   - A written risk assessment
   - Separate staff logins with MFA
   - Access logs
   - A tested restore from backup
   - A data-retention policy
   - A breach-response plan (you must tell the clinics within 60 days at most)

**About next week:** call both clinics now, before they change their routines. Tell them you're finishing the compliance and security work, and give them a firm date 3–4 weeks out. Leave enough slack that you won't have to move it twice. Use next week for staff training with fake data so you keep the momentum. Clinics will hear "we're protecting your patients" as a reason to trust you. A breach in week two would likely end your business and could bring HIPAA penalties on them too.

If they push for next week, don't skip the review. Even a stripped-down form with just names and appointment times is still PHI. They can keep their current intake process for three more weeks.

This isn't legal advice; an hour with a healthcare attorney is worth paying for here.

Sources: NVD on CVE-2025-48757 (May 2025); Wiz on Moltbook (Jan–Feb 2026); *The Great Mental Models* p. 77 (outside review); *Clean Agile* pp. 56–61 and *The Mythical Man-Month* p. 24 (move the date early, don't cut quality).