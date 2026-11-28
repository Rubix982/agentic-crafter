# Drop release: design recommendation

**Short version:** run each drop as a short entry window followed by a random draw, instead of a race. That one decision removes the traffic spike, makes overselling impossible by construction, and takes away the speed advantage bots have. What's left is small: one web app, one Postgres database and a hosted payment provider.

## Assumptions

- About 500 pairs over 10–15 sizes, so 30–60 pairs per size.
- Next drop: 30,000–100,000 people, plus bots.
- Your hosted shop keeps the everyday store; this app runs only drops.
- A payment provider (e.g. Stripe) that can save a card for a later charge and gives each card a fingerprint.

## The first decision: race or draw

With 500 pairs and 30,000 people, about 98% leave empty-handed either way. What changes is who wins. A race rewards speed, which is what bots are built for, and puts every request into the same few seconds. In a draw it's luck. A bot can only improve its odds by entering many times, and duplicate entries can be found and removed before anyone pays.

The engineering follows:

- **Load.** Even if all 30,000 enter in the first five minutes, that's about 100 a second. One modest server and database handle it.
- **Overselling.** Stock is allocated once, by one job, after entries close. Nothing races on the stock count.
- **Charging.** Only winners are charged, so nobody pays for a shoe that doesn't exist.

Check first whether your shop platform has a draw add-on with duplicate detection. Buying may be enough.

## How the draw works

1. **Entry:** at the announced minute the form opens for 30–60 minutes (longer is fine). Say plainly that entry time doesn't affect the odds. The customer verifies a mobile number by SMS (reject VoIP numbers), picks a size, gives a shipping address and saves a card through the provider's hosted form. Nothing is charged yet.
2. **Dedupe:** after close, keep one entry per phone, card fingerprint and normalised address. Flag clusters such as many entries from one IP range or brand-new accounts. Someone reviews the flags before the draw. This is your main bot defence, and it works because nobody has paid yet.
3. **Draw:** per size, shuffle valid entries; the first N win and the next ~20% form a waitlist. One database transaction.
4. **Charge:** charge each winner's saved card with the entry ID as idempotency key. A declined card, or one needing extra authentication, gets a payment link valid for two hours, then the pair passes to the waitlist. Losers get an email and were never charged.

A full-price hold on every entrant's card would guarantee funds but tie up money for ~29,500 people who lose. Saving cards is kinder.

Publish the rules before the drop and the counts after: entries, duplicates removed, winners per size. Optionally publish a hash of the random seed before close and the seed after, so anyone can re-check the draw.

## Rules that must never break

- **No more winners than pairs per size.** The draw counts winners against stock inside its transaction and aborts on a mismatch.
- **One entry per person per drop.** Unique constraints on (drop, phone) and (drop, card fingerprint), so the database refuses the second.
- **Charge exactly once.** An idempotency key on every charge, plus an order status (won → charging → paid/failed) updated by the provider's webhook. Retrying a timed-out charge is then safe.
- **Every call to the payment, SMS and email providers has a timeout.** SMS is the quiet dependency: if it fails or hits its send-rate limit at the minute, nobody can enter. Check that limit, and decide in advance to extend the window if it fails.

## The system

One web app in whatever your developers know best, one managed Postgres with point-in-time recovery, and the three providers. No microservices, queues, caches or multiple regions; none earns its cost here. Keep the dedupe and draw logic in a plain module with no web or database code, so you can test it on 100,000 fake entries in seconds.

Serve the release page as static HTML from a CDN. On drop days, size the server and database up for a few hours. Put the app behind per-IP rate limits and a bot challenge on the entry form.

## Seeing it work

Load-test the entry flow at ten times last turnout (Pokémon GO's launch hit nearly fifty times Niantic's most optimistic estimate). During the window, watch entries per minute, errors and SMS verification success; after the draw, charge success. Before every drop, push one scripted entry through the real production form.

## Data and access

You'll hold phones and addresses of tens of thousands of non-buyers. Card data stays with the provider. Delete losers' details after a fixed period, e.g. 30 days, keeping at most a hashed phone number to spot repeat abusers. Let only one or two people run the draw or trigger charges, and log both.

## First slice

Entry form → database → confirmation email, deployed to production by an automated pipeline. Then the draw on fake data, then charging in test mode, then dedupe. Before the first real drop, rehearse end to end with staff and friends on a $1 product.

## If you keep first-come-first-served

- Put a hosted waiting room in front (Cloudflare and Queue-it sell them) that shuffles everyone who arrived before the minute and admits a fixed rate.
- Reserve stock with one atomic update (`SET remaining = remaining - 1 WHERE size = ? AND remaining > 0`) that expires after five minutes; take payment only while the reservation is held.
- Bots still crowd the front, so you still need verified accounts and post-sale cancellation of duplicates. More work, and a weaker fairness story.

## Open questions

- Will your customers accept a draw? Sneaker buyers know them from Nike's SNKRS app.
- Which countries do you sell to? In Europe, strong customer authentication can push some later charges back to the customer, so expect more payment links.
- How should paid orders reach fulfilment: CSV export or the shop platform's API?
