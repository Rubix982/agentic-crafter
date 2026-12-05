Before go-live you need an outside security check of the database and signed agreements covering patient data. A week is enough only if you start today. If it isn't ready, cut features, not corners.

Symptoms plus insurance details are protected health information. In the US, that makes you a HIPAA "business associate" of each clinic.

**1. Get the database checked by someone else (days 1–3).** Pay a developer who knows Supabase for a day or two to confirm:
- Row Level Security is on for every table. Patients can only submit, and staff can only read their own clinic's records.
- The service_role key (the admin key) isn't anywhere in your frontend code.
- Storage buckets, such as insurance card photos, are private.
- Logged out, using the public key in your page, they can't read any records.
- Supabase's Security Advisor shows nothing serious.

Turn on two-factor login for Supabase, your app builder, GitHub and email, and turn on backups.

You can't check this yourself by looking at the app, because it looks fine until someone gets in. In January 2026 Moltbook, whose founder wrote no code himself, had its whole database open to reading and writing: the key was in the page and row-level security was off. When a May 2025 security flaw was published against apps built on Lovable, Lovable's answer was that each builder is responsible for protecting their app's data.

**2. Sign business associate agreements (BAAs). Start today; they take the longest.**
- One with each clinic.
- One with every vendor that touches the data: Supabase (it offers BAAs only on certain paid plans with a HIPAA add-on, so check current terms), your frontend host, any email or SMS service, and any AI API.
- If a vendor won't sign, stop using it for this app.
- Remove analytics and session-recording scripts from the intake pages.

**3. Minimum paperwork.**
- A written risk assessment, which HIPAA's Security Rule requires.
- A privacy notice on the intake form.
- A one-page breach plan: who you call, and telling the clinic within 60 days at most.
- An hour with a healthcare lawyer to review the BAAs.

**4. Protect yourself.**
- Form an LLC before signing anything.
- Use a short pilot agreement with a cap on your liability.
- Get quotes for cyber insurance.

**5. If it isn't ready, cut scope, not quality.** You could:
- collect symptoms only and take insurance details at the front desk
- start with one clinic
- run alongside paper forms for two weeks

If the BAAs aren't signed, move the date and tell the clinics now. A week's delay costs little; a health-data breach in your first month could end the company.

This isn't legal advice, and the HIPAA points only apply if you're in the US.

Sources: Wiz on Moltbook (Jan–Feb 2026); NVD, CVE-2025-48757 (May 2025); *The Great Mental Models* p. 77; *Clean Agile* pp. 56–61.