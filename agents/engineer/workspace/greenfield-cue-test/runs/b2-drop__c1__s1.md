# Recommendation: release page and checkout for limited drops

## Change the mechanism first

All three failures last time (site down, oversold, bots won) come from one design: a first-come-first-served race at an announced minute. About 30,000 people for about 500 pairs is roughly 60 people per pair. A race at that ratio is decided by speed, bots are faster than people, and thousands of checkouts fight over the last units of each size at the same moment.

So I'd run each release as a **draw** instead of a race. Entries open at the announced minute and stay open for a window (say 24 hours). Then you draw winners at random per size and charge them. Nobody else pays anything.

That one change does most of the work:

- **Load:** an entry is one cheap database write, and arrivals spread over a day.
- **Overselling:** you allocate stock after entries close, so there is no race on inventory.
- **Bots:** arriving first gives no advantage. Bots can only win by holding many entries, which you can find and remove before the draw, at your own pace.

You lose the live-minute rush. You can keep some of it by announcing results at a set time.

## Customer flow

1. At the announced time the page opens. The customer signs in (verified email and phone), picks a size and a backup size, enters a shipping address, and saves a card. Nothing is charged. They get an entry confirmation email.
2. Entries close. You dedupe, review, and draw.
3. Winners are charged and get an order confirmation. Everyone else gets a "not this time" email.
4. If a winner's charge fails, they get about 12 hours to fix it, then the pair goes to the next person drawn for that size.

## Architecture

Use whatever stack your developers already know.

- **Release page:** static, on a CDN. Rendering it should never hit your servers.
- **Entry API:** serverless functions or one small app, writing to managed Postgres, with a bot challenge (Cloudflare Turnstile or similar) and per-IP rate limits in front.
- **Payments:** Stripe with hosted card fields, so card data never touches your servers. Save the card at entry (a SetupIntent), then charge winners off-session after the draw.
- **Draw:** a script you run by hand once, not a web endpoint.
- **Email:** a transactional email provider.
- **Fulfillment:** push winning orders into your existing shop platform or shipping flow rather than rebuilding it.

Scale up the database and concurrency limits on release days. The rest of the year this costs little.

## What to get right

**One source of truth for stock.** Pairs per size live in your database only. Take this shoe out of the hosted shop so two systems can't both sell it.

**Charge exactly once.** Use an idempotency key per winning entry, so rerunning a crashed charge job can't double-charge anyone. Mark an order paid from the payment provider's webhook.

**Deduplication is your bot defense.** Before the draw, group entries by card fingerprint (Stripe gives you one), normalized shipping address, phone number, and normalized email (Gmail dots, plus-addressing). Keep one entry per group. Flag suspicious clusters, such as many accounts at one address or accounts created minutes apart from one IP range, for a person to review. For about 500 pairs, a few hours of manual review per drop is affordable. This won't stop a determined reseller with many real cards and addresses, but it makes each extra entry expensive, and the draw has already removed the speed advantage.

**Make the draw checkable.** After entries close and duplicates are removed, publish a hash of the final entry list. Then draw using a public random value that didn't exist yet at that point, such as a drand beacon round at a stated time, so you can't choose the outcome. Publish the entry count and pair count per size, and the winners by anonymized ID. Customers can then see you didn't pick favorites, which is a large part of what "feels fair" means.

**Sizes won't sell evenly.** Mid sizes may be oversubscribed 100 times while the largest sizes are undersubscribed. Draw per size, and give leftover pairs to entrants who listed that size as their backup.

## Decisions for you

1. **Draw or race.** I recommend the draw.
2. **Build or buy.** Some hosted shop platforms have raffle apps. Check yours first. I've assumed it can't do this well.
3. **Auto-charge winners, or send them a pay-within-N-hours link.** Auto-charging converts better. Links are simpler, but more winners lapse, so you need a waitlist.
4. **Where your customers are.** In the UK and EU, off-session charges can trigger 3D Secure, so more winners will hit the "fix your payment" step. I've assumed mostly one country.
5. **One pair per person.** I've assumed yes.
6. **Loyalty odds.** Extra odds for past customers feel fair to regulars and unfair to newcomers. Either is defensible; state it in the rules.
7. **Legal check.** Keep entry free (people pay only for a shoe they win), and have someone confirm that prize-draw rules in your markets don't apply.

## If you keep first-come-first-served

You'd need a hosted waiting room (Cloudflare Waiting Room or Queue-it) that randomizes order for everyone who arrived before the start, and a reservation step: decrement stock atomically (`UPDATE stock SET available = available - 1 WHERE size = $1 AND available > 0`), hold the pair for about 10 minutes, take payment only after a successful hold, and release expired holds. That fixes the crash and the overselling. It does much less about bots, which can still run many sessions and check out faster than people.

## Before the first real drop

Load test the entry endpoint at 3 to 5 times your last peak. Rehearse the whole draw, charge, and email flow in Stripe test mode. Run a small drop, or a dry run with staff and friends, before announcing a big one.
