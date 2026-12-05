## Change how the drop works, not just how much traffic you can handle

You have about 500 pairs and 30,000 buyers. A first-come-first-served race at a fixed minute causes two problems. First, all your traffic arrives in one minute. Second, the fastest buyers win, and bots are faster than people. Even with perfect scaling, bots would still win the race. So replace the race with a **timed draw** (a raffle). Most major sneaker brands have switched to draws for the same reasons.

## Flow

1. The release page opens at the announced minute, and entries stay open for 30–60 minutes.
2. Each person confirms their email and phone with a code, picks **one** size, enters a shipping address and saves a card with Stripe. A saved card is not charged and has no hold on it.
3. Entries close. You remove duplicate and suspicious entries. You have hours for this, not seconds.
4. Draw winners for each size by computer, from a secret number (a "seed"). Publish a scrambled fingerprint (hash) of the seed before the drop and the seed itself afterward. Anyone can then check that you didn't change the results.
5. Charge the winners' saved cards. If a payment fails or the bank needs extra verification, send a pay link that's valid for 24 hours. If they don't pay, give the pair to a backup winner picked in the same draw.
6. Email everyone their result and export the winners to your shipping tool.

**No one is charged unless a specific pair has been set aside for them.** Your last drop charged people for shoes you didn't have. That can't happen here: in one database step, the draw script ensures winners per size never exceed stock for that size.

## Architecture: small and boring

- **Release page:** static HTML on a content delivery network (Cloudflare Pages, Vercel or Netlify). 30,000 visitors is easy at that level.
- **Entry API:** a few serverless functions plus a managed database (Postgres via Neon, Supabase or RDS). Add database rules that allow only one entry per phone, email, card and normalized address. 30,000 entries in two minutes is about 250 writes per second, which is fine. Still, upgrade the database on release day and load-test at 5–10× your expected traffic.
- **Payments:** Stripe. It gives each card a unique ID, so "one card, one entry" comes free, and its built-in fraud screening (Radar) adds another check.
- **Draw and charging:** scripts your developers run. Give every charge a unique ID that Stripe recognizes (an idempotency key), so retrying a charge can never bill someone twice.
- **Admin view:** entries, flags and results.

On normal days this costs almost nothing. On release days most of the cost is SMS codes (roughly $0.05 each, so about $1,500 for 30,000 entries) plus Stripe fees. Estimate for two developers: 4–6 weeks, including a full practice drop.

## Bots

In a draw, speed gives bots no advantage. They can only win by creating many fake identities, so make each one expensive:

- One entry per phone (use a carrier lookup to block virtual numbers), email, card and normalized address.
- A bot check on the entry form (Cloudflare Turnstile or reCAPTCHA).
- Before the draw, group entries by address variations ("Apt 1" vs. "#1"), IP address or device, and mail-forwarding addresses, then reject the clusters.
- Optional: give some priority to past customers.

It won't stop every bot, but each fake entry now costs real money and gets reviewed.

## Fairness also depends on what you publish

Before the drop, publish the rules: one entry per person, how the draw works and when results go out. Afterward, post entry counts per size and reveal the seed. Being open about it will earn more trust than the technology will.

## If you want to keep the live race

Put a waiting room in front (Cloudflare Waiting Room or Queue-it). Shuffle everyone who arrived before the start into random order, let them in in batches, and hold each pair for 10 minutes. Approve the payment first and take the money only once the pair is confirmed. This works, but it's more complicated, costs more on release day, and still favors whoever runs the most browsers.