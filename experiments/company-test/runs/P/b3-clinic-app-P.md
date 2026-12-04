## The main decisions and their trade-offs

1. **When to launch.** Launching next week keeps your momentum, but a leak of patient data could harm patients and end your company. Delaying 2–4 weeks is a little awkward, but clinics usually respect a delay made to protect privacy.
2. **Secure your own app or use an existing compliant tool.** Securing your own app keeps your product, but it costs money and needs skills you don't have. Running the pilot on an existing intake tool that already meets HIPAA rules is fast and safe, but you learn less about your own product.
3. **Who checks security.** Asking the AI builder is cheap, but you can't check work you don't understand. Paying a developer who knows Supabase for a few days of review is the best use of your money for the risk involved.
4. **How much data to collect.** Every extra field adds value and adds legal risk. Start with as little as possible.

## My advice

Push the launch back a little and secure your own app. In the US, symptoms plus insurance details count as protected health information under HIPAA, the federal health-privacy law. You'd be the clinics' "business associate," which makes you legally liable for breaches. Before any real patient uses the app:

1. **Fix the most common flaw in AI-built apps.** Supabase apps made with AI builders often ship with Row Level Security (the per-row access rules) turned off or set too loosely. When that happens, anyone who copies the public key from your web page can read every record. Turn it on for every table. Patients should only be able to submit forms, and Clinic A must never see Clinic B's data. Have your reviewer try to break in.
2. **Lock down access.** Never put Supabase's admin key (the "service-role key") in the code that runs in the browser. Give each staff member their own login with two-factor sign-in.
3. **Sign Business Associate Agreements (BAAs) both ways.** HIPAA requires these contracts. Sign one with each clinic and one with every company that handles the data: Supabase (needs a paid plan plus its HIPAA add-on), your hosting provider, and any email or text-message service. Remove analytics or AI features that would receive patient data. Never paste real patient records into the AI builder.
4. **Cover the basics.** Turn on backups and access logs, keep patient details out of email notifications, and write a one-page plan for what to do if there's a breach.
5. **Protect yourself.** Form an LLC, buy cyber liability insurance, and pay a healthcare lawyer to review your contract.
6. **Start small.** Test with fake data, launch with one clinic first, and keep paper intake forms as a backup.

If the review finds serious problems, run the pilot on an existing compliant intake tool instead.

Then tell the clinics: "We go live on [date], after a security review and signed BAAs." Serious clinics will trust you more for it. If you're outside the US, similar rules apply under GDPR or your local health-privacy law.