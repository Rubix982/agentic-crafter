**You're about to store health data, which is heavily regulated and a common target for attackers. Next week is probably too soon to take real patient data.** Here's what has to happen first.

**1. Treat this as HIPAA data (if you're in the US)**
Symptoms plus insurance details count as protected health information. The clinics are "covered entities," which makes you their "business associate." You need:
- A signed **Business Associate Agreement (BAA)** with each clinic.
- A BAA with **every vendor that touches the data**. That includes Supabase, which only signs one on its paid HIPAA setup (free and basic plans don't qualify). It also includes your hosting, any email or SMS service, and the AI app builder if it hosts your app or sees the data. If a vendor won't sign, patient data can't go through it.
- **No patient data in** analytics, session recordings, error logs or AI prompts.

Outside the US, GDPR, PIPEDA and similar laws set comparable rules.

**2. Check Supabase's "Row Level Security"**
This is the most common serious flaw in AI-built Supabase apps. Your app's public key is visible to anyone by design. Without Row Level Security rules on every table, a stranger could download your whole database. Confirm that:
- Row Level Security is on for every table and has real rules.
- Clinic A can't see Clinic B's patients.
- Patients can submit forms but can't read anyone else's.
- The "service role" key never appears in front-end code.
- File storage is private.

**3. Pay an expert to try to break it**
Hire a backend or security developer for 2–5 days (roughly $1–5k) to review your access rules, logins and keys, and to attack the app. You can't vouch for code you can't read. This is the best money you'll spend this year.

**4. Cover the security basics**
- Two-factor login for clinic staff and for your own admin and Supabase accounts.
- Automatic backups you've actually tested restoring.
- Logs of who viewed what.
- Each person gets only the access they need.

**5. Do the paperwork**
- A privacy policy and a patient consent screen.
- A basic HIPAA risk assessment.
- A written breach plan: who you call, and how you notify clinics and patients within the legal deadline.
- An LLC (so you aren't personally liable), cyber liability insurance, and clinic contracts that limit your liability.

**6. Have a realistic timeline conversation**
Tell the clinics: "We're finishing security and compliance work. We'll run a pilot with test data next week and go live with patients in 3–4 weeks." Their compliance staff will ask for a BAA anyway, so raising it first makes you look credible.

The tradeoff is simple. A short delay costs you very little. A breach in your first month could end the company, expose you to fines and personal liability, and hurt real patients. Founders who handle this well don't skip these steps; they fix them before launch.