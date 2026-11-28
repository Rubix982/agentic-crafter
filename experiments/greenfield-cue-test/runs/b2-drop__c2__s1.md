# Drop release page: design recommendation

## Replace the race with a draw

At your last release there were about 60 people for every pair. When 30,000 people race for 500 pairs at one minute, everyone arrives in the same seconds, the stock count is fought over thousands of times a second, and the fastest clients win, which means bots. All three of your failures come from that race.

I'd run each release as a timed entry window followed by a random draw. The announced minute is when entries open. People pick a size, save a card, and get a "you're entered" confirmation. When the window closes (I'd start with 30–60 minutes), you remove duplicate and bot entries, draw winners per size, charge only the winners, and email everyone the result.

What this changes:

- **Load.** Being first no longer helps, so arrivals spread out. 30,000 entries in 30 minutes is about 17 per second; even all in the first two minutes is about 250 small writes per second. One server and one Postgres database handle either.
- **Overselling.** Stock is touched once, by the draw, after entries close. Nobody is charged until a specific pair is assigned to them.
- **Bots.** Speed is worthless. Bots can only win by entering many times, and those entries can be removed before the draw, with a person looking.
- **Fairness.** The rule fits in one sentence: one entry per person, winners picked at random.

This is a brand decision as much as a technical one, so settle it first. First-come-first-served is possible (see near the end) but costs more and handles bots worse.

## How I'd build it

One web app in the stack your developers already know, one Postgres database, on a managed host (Render, Fly, Heroku or similar). Keep the hosted shop for everything else; this app only runs drops.

- **Release page:** static, served from a CDN, so it loads even if the app struggles. Only the entry form talks to the app.
- **Payments:** Stripe. Save the card at entry with a SetupIntent via Stripe Elements, with no charge. Avoid authorisation holds: 30,000 people would see a pending charge, the complaint you already had. Card details stay with Stripe, keeping PCI scope small, and Stripe's card fingerprint is your best free bot signal.
- **Data:** entrants (verified email); entries, unique per person per release; and one row per physical pair (release, size, assigned entry). The draw fills pair rows in one transaction. A pair you don't have has no row to assign, so the database itself can't oversell.
- **Draw:** a script, run by hand at first, that shuffles cleaned entries per size, assigns pairs, and keeps the rest as ordered alternates. Log the random seed; to show fairness, publish its hash before entries open and the seed afterwards.
- **Charging winners:** charge saved cards off-session with one idempotency key per pair, so a retry never charges twice. Some charges will fail or need bank confirmation (common in the UK and EU). Those winners get a pay link with a deadline, say two hours, after which the pair goes to the next alternate.
- **Email:** a transactional provider with your domain authenticated, or 30,000 emails at once will land in spam.
- **Fulfilment:** export winners as CSV, or create orders in your shop platform by API if it allows that. Open question.

## Bots and duplicates

Before the draw, drop entries sharing a card fingerprint, a normalised shipping address, a phone number, or an email that differs only by dots or plus-tags. Put an invisible challenge (Cloudflare Turnstile or hCaptcha) on the entry form. Ship only to the entry's address, one pair per person. SMS phone verification costs a few cents per entrant; add it if the first draw shows heavy duplication.

## Things to watch

- **Stripe limits and outages.** Live mode allows roughly 100 write requests per second by default. If entries bunch into the first minute, saving cards could hit that. Check the current limit, ask Stripe to raise it before the drop, and retry with backoff. If Stripe has an outage during the window, extend the window.
- **What the shop platform did for you:** sales tax or VAT, receipts, refunds, chargebacks. Stripe Tax can cover tax; decide who owns refunds.
- **Personal data.** You'll hold names, addresses and phone numbers for tens of thousands of people per drop. Delete non-winners' data after the draw unless they opted into marketing. Limit stock changes, running the draw and refunds to two or three people with 2FA.
- **Release-day spend.** Scale the app and database up the day before. Load-test a staging copy at three times last turnout.
- **Seeing it work.** Watch entries per minute, error rate and Stripe failures during the window, with an automated check submitting a test entry every minute.

## First slice

Build the whole flow thin: release page, entry with size and saved card in Stripe test mode, draw script, winner charge, result emails. Run a fake drop with staff and friends a few weeks before the real one. This version is one to keep and grow.

## If you keep first-come-first-served

You'd need a paid waiting room in front (Cloudflare Waiting Room or Queue-it) admitting people at the rate checkout can handle, and a ten-minute hold on one pair per shopper, taken by an atomic stock decrement and released if unpaid. To stop fast refreshers winning you'd randomise the order of first-minute arrivals, which is a draw with more moving parts.

## Assumptions and open questions

Assumed: card payments, mostly domestic shipping, turnout growing toward 100,000. Open: whether customers need accounts, and whether you ship internationally (tax, bank confirmation, address matching).
