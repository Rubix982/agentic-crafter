# Drop release: design recommendation

## Run a draw, not a race

All three problems come from the same place. A first-come-first-served sale at a set minute rewards speed, so everyone arrives at once, the system has to stay correct under its worst load, and bots win because they are faster than people. The cheapest fix is to stop making it a race.

Open an entry window of 24 to 48 hours. Each person signs in, picks a size, enters an address and saves a card without being charged. When entries close, you remove duplicates and likely bots, then draw winners at random for each size, up to that size's stock. Winners are charged and get a confirmation. Everyone else is told, and never charged.

What that does to each problem:

- **Downtime.** 30,000 entries over a day is light traffic. Even if a third arrive in the first ten minutes, that is about 17 per second, which one modest server handles.
- **Overselling.** Winners are picked offline against a known count per size, so two people can never claim the same pair.
- **Bots.** You have hours to review entries instead of milliseconds. Speed stops helping, and each bot entry needs its own verified account, phone number and card.
- **Fairness.** Every valid entry in a size has the same chance, and you can explain how in one sentence.

What you lose is the launch-minute rush. If that matters to the brand, see Option B, but I'd try the draw for one release first.

First, check whether your shop platform already has a draw app that allows one entry per verified customer and charges only winners. If so, use it and skip most of what follows.

## Building the draw

This assumes a processor that can save a card and charge it later; Stripe and most others can.

1. **Entry form:** email and SMS phone verification, a CAPTCHA, size, address, and the card saved through the processor's hosted fields so card numbers never touch your servers.
2. **Database:** Postgres is plenty. Unique constraints on account, phone number and card fingerprint (processors give the same card the same fingerprint) make duplicate entries fail at insert.
3. **Draw script,** run after entries close: drop duplicate addresses, review clusters such as patterned emails or many entries from one IP, shuffle each size with a recorded seed, take winners up to that size's stock and keep the rest as an ordered waitlist.
4. **Charging:** charge each winner's saved card. Some charges will fail, from low funds or because the bank demands 3-D Secure when the customer isn't present (common in Europe). Send those winners a payment link with a 24-hour deadline. If they miss it, the pair goes to the next person on that size's waitlist.
5. **Orders and email:** push paid orders into your existing platform (API or CSV import) so fulfilment doesn't change; send results via a transactional email provider.

For two developers this is a few weeks of work, mostly in steps 3 and 4. Afterwards, publish the numbers: entries per size, entries removed as duplicates, winners per size. It costs nothing and answers most "it was rigged" complaints.

## Option B: keeping the timed minute

**A waiting room in front of checkout.** Buy one from a CDN provider or specialist vendor; this is where release-day budget should go. Give everyone who arrives before the start minute a random place in line, so refreshing at 11:59:59 gains nothing, and admit people only as fast as checkout has been load-tested to handle.

**Reserve before charging.** Store one row per physical pair. Claiming one is a single statement (in Postgres, an `UPDATE` that picks a free row with `FOR UPDATE SKIP LOCKED`), so two people can never hold the same pair. Holds last about ten minutes. Authorise the card during the hold; capture only if the hold is still valid, otherwise release it. Every charge carries an idempotency key so a retry can't charge twice. Expired holds go back to stock. This is what stops charging people for shoes you don't have.

**Bot checks before the queue.** Joining the line requires a signed-in, phone-verified account created before the announcement. One place per account, one pair per card and per address.

Bots will still do better in a race than in a draw, so expect to cancel some orders afterwards. Load-test the full path at several times last release's traffic, and do a dry run with staff and real cards.

## Decisions for you

- **Draw or race.** I recommend the draw.
- **How much friction.** Phone verification makes each bot entry cost more but loses some real customers. An account-age rule also shuts out new fans.
- **Backup size.** Popular sizes will be heavily oversubscribed; a second-choice size uses stock better but complicates the draw.

## Watch out for

- **Lottery rules.** Some countries regulate draws that require payment to enter. Entry here is free and winners pay the normal price, which is usually treated differently, but check where you sell.
- **Personal data.** You'll hold phone numbers and addresses for tens of thousands of people. Keep only what you need and decide in advance when non-winners' data is deleted.
- **Saved cards.** Say plainly that nobody is charged unless they win. Some banks show a small verification hold when a card is saved, and people read it as a charge.

## Assumptions

- About 500 pairs, 10 to 15 sizes, sold in one or a few countries.
- Your platform has an orders API or import.
