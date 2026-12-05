**Buy before you build.** Try a draw app on your current shop platform for one drop. If you're on Shopify, these usually cost tens of dollars a month. If you want to keep first-come-first-served, a hosted waiting room does that job: Cloudflare Waiting Room comes with the Business plan at about $200–250 a month and can run only in drop months. Queue-it is the other option, priced by quote. Build your own only if those can't apply the rules you want. If you do build, here is the design.

**1. Run a draw instead of a race.** With 30,000 people chasing about 500 pairs, first-come-first-served rewards whoever is fastest, and that's the bots. Announcing the exact minute also creates the spike that takes stores down. Instead, open an entry window at the announced time (2 to 24 hours) and draw winners after it closes. Speed no longer matters, the load spreads out, and you can't oversell because you pick only as many winners per size as you have pairs.

**2. Entry is the only busy request.**
- People make an account and verify their email in the days before the drop, so that work isn't happening at release time.
- An entry is a size, a shipping address and a card saved through Stripe's embedded payment form, with no charge yet. Card details stay in Stripe's frame, so you stay on PCI's simplest yearly self-assessment form (SAQ A). Keep analytics and chat scripts off that page.
- For bots, put a challenge such as Cloudflare Turnstile on the form. Allow one entry per verified email, per card (Stripe gives each card a fingerprint) and per cleaned-up address. Enforce email and card with unique database constraints so duplicates fail at the database. Avoid text-message verification: anyone can make an open SMS form send texts to premium numbers, and you pay for each one.

**3. The draw.** One developer runs a script by hand after entries close. It flags clusters (variants of the same address, throwaway email domains, IP ranges), shuffles each size with a recorded random seed, and picks as many winners as you have pairs in that size. Everyone else goes on a ranked waitlist. All the picks are saved in one database transaction. Publish the rules and the entry count, because that's what makes it feel fair.

**4. Charging.** A background job charges the winners. It reuses the same Stripe idempotency key every time it retries a winner, so re-running it can't charge anyone twice. The handler for Stripe's notifications checks their signatures, records which events it has handled, and copes with repeats and events arriving out of order. If a bank asks for extra verification or declines, the winner gets a payment link valid for 24 hours. Unclaimed pairs go to the next person on that size's waitlist. The rule that must always hold: nobody is charged without a pair set aside for them.

**5. Results.** Show each person's result on their account page, marked private so a CDN never caches one person's page and shows it to another. Also send it by email. 30,000 emails puts you over Gmail's 5,000-a-day bulk-sender threshold. Weeks ahead, set up SPF, DKIM and DMARC through a transactional email provider, with the From address on your authenticated domain. Keep result emails separate from marketing mail, which needs consent and one-click unsubscribe.

**6. Hosting.** Put drops on their own subdomain so that if it fails, the main shop keeps selling. Serve the page as static files from a CDN. Behind it, run one small app and a managed Postgres database. Scale up the day before and back down after. Even if half the entrants come in the first minute, that's about 250 inserts a second, which is easy for one database.

**7. Drop days.**
- Load-test at 5–10× your last crowd, with Stripe in test mode so no real card is charged. Hype grows: Pokémon GO tested at 5× its most optimistic estimate and real traffic was nearly 50×.
- Stop deploying 48 hours before. Have both developers on hand for the window and the draw.
- Do a staff dry run a week before. The system sits idle between drops, so problems won't show up on their own.
- Set a cloud budget alert, knowing it only warns you and doesn't cap spending.

**If you keep first-come:** use a waiting room that puts everyone present at opening in random order. Hold one pair per admitted buyer for 10 minutes with a single atomic `UPDATE stock SET left = left - 1 WHERE size = ? AND left > 0`, and charge only against a held pair.

**Decisions for you**
- Draw or first-come?
- How long is the entry window?
- Save the card now, or place a hold on it? A hold means fewer failed payments later, but about 29,500 people who don't win see a pending charge.
- One pair per person across all sizes?

Sources: Nygard, *Release It!* pp. 88–90; Beyer et al., *SRE Workbook* pp. 231, 351; Kleppmann, *DDIA* p. 243; Stripe docs (idempotent requests, webhooks, PCI guide); Google email sender guidelines; Twilio on SMS pumping; RFC 9111.