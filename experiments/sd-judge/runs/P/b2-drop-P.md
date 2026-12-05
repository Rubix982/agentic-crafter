## Main design decisions and trade-offs

**1. How pairs are allocated**
- **First come, first served:** People like the hype of a drop minute, and the rules are easy to explain. But this is what caused your 30,000-person spike. It rewards bots and fast connections, and it needs a queueing system that can absorb huge bursts.
- **Timed raffle** (an entry window, then a random draw): The spike becomes manageable, speed stops mattering, and it's clearly fair. The downsides are less drop-minute excitement, a wait before people learn if they won, and the need to remove duplicate entries.

**2. When to take payment**
- **Charge right away:** Simple, but you charge before stock is confirmed. That's how people got charged for shoes you didn't have.
- **Place a hold on the card at entry, charge only winners:** You know winners can pay. But you'd put holds on 30,000 cards, and holds expire after about 7 days.
- **Save the card at entry, charge only winners:** No holds, and the payment provider (e.g. Stripe) gives each card a unique ID you can use to catch duplicate entries. Some charges will fail or need the customer's bank to verify the payment (3-D Secure), so you need a backup plan.

**3. Tracking stock**
- **A counter in memory or a cache:** Fast, but two buyers can grab the "last" pair at the same moment.
- **One database row per physical pair, with rules that stop a pair being assigned twice:** Overselling becomes impossible. At 600 rows, speed doesn't matter.

**4. Stopping bots vs. annoying real fans**
- A CAPTCHA is free but weak on its own. Verifying emails or phone numbers works (texts cost money). Allowing one entry per card, address and phone is strong, though you have to normalise addresses. Every extra check means fewer bots but more hassle for real fans.

**5. Hosting**
- **Serverless with a managed database:** Almost free between drops and scales on demand. Watch for slow cold starts and database connection limits.
- **Fixed servers:** Predictable, but you either pay for idle time or scale them by hand.
- **A paid waiting-room service:** Essential for first come, first served; costs money per event.

**6. Build or buy:** Raffle apps already exist for hosted shops. Building your own gives you full control over the fairness rules.

## Recommendation

**Switch to a raffle.** Keep the announced minute as the moment entries open, and leave entries open for several hours (24 hours is kinder to fans in other time zones). Then draw.

**How it works:**
1. **Release page:** A static page served from a CDN (e.g. Cloudflare Pages or Vercel), so it stays up whatever the crowd.
2. **Entry:** Email verification, Cloudflare Turnstile (a free CAPTCHA), pick a size, enter a shipping address, and save a card through Stripe without charging it. Store the card ID, normalised address, email, phone and IP address with the entry.
3. **Duplicate check:** After entries close, keep one entry per card, address, email and phone. Flag suspicious patterns: slight variations of the same address, disposable email addresses, many entries from the same IP range. With about 500 winners, a person can review the flagged entries by hand.
4. **Draw:** For each size, pick winners with a cryptographically secure random generator. Also draw a ranked waitlist per size. Publish the rules in advance and keep a record of the entry list and random seed so you can prove the draw was fair.
5. **Allocation:** A table with one row per physical pair. A winner is assigned with `UPDATE … WHERE entry_id IS NULL`, and a uniqueness rule on `entry_id` stops anyone getting two pairs. Overselling can't happen.
6. **Charging:** A background job charges winners, using Stripe's idempotency keys so nobody is charged twice. If a charge fails or needs bank verification, email a payment link that's valid for 24 hours. Unpaid pairs go to the next person on the waitlist.
7. **Confirmation:** Send a confirmation email and pass the order to your existing shop or fulfilment process.

**Infrastructure:** Serverless functions plus a managed Postgres database with connection pooling (e.g. Neon or Supabase). Move the database to a bigger plan on release days. Before the first real drop:
- Load-test with a tool like k6 at about 3× your last crowd.
- Run a dry-run "staff drop".
- Monitor how fast entries arrive, error rates, and Stripe's payment notifications.

**Cost:** Mostly Stripe fees on actual sales. Turnstile is free, the database is tens of dollars a month, and release days cost a bit more for the database upgrade.

**Why this suits your team:** The design avoids the hard problems. There's no huge real-time spike, no race for stock, and no charges for shoes you don't have. Two developers can build it in a few weeks.

**If you must keep first come, first served:** Put a waiting room in front (e.g. Cloudflare Waiting Room), and shuffle the order of everyone who arrives before the start. Hold a specific pair for 10 minutes when someone picks a size, place a hold on their card instead of charging it right away, and release pairs nobody pays for. This still favours bots and is riskier to run.