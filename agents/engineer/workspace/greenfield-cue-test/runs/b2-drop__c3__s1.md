# Run the drop as a short draw, not a race

## Recommendation

You have about 30,000 people wanting about 500 pairs. A first-come-first-served checkout turns that into a race, and the race caused all three failures: everyone arrives in the same second (the site falls over), stock is checked and paid for in separate steps (people charged for shoes you don't have), and the fastest client wins (bots).

Change the mechanism instead of building a faster race. At the announced minute, open entries for a fixed window, say 30 minutes. Each person enters once: picks a size, gives a shipping address, saves a card. When the window closes, remove duplicate entries, draw at random per size, and charge the winners. Everyone else gets a "not this time" email.

What this buys:

- **Load.** Arriving at 10:00:00 gains nothing, so the spike flattens. Even 30,000 entries in two minutes is about 250 small writes a second, well within one ordinary database.
- **Overselling.** Nobody is charged until the draw, and the draw charges at most the stock for each size.
- **Bots.** Speed stops mattering. Multiple entries still matter, but you get to find and remove them before anyone is charged.
- **Outages.** If the site is down for ten minutes, you extend the window. In a race, those ten minutes are the release.

You lose the thrill of buying at the exact minute. Many sneaker brands already run raffles like this, so customers will recognise it.

## What to build

One web app in whatever stack your developers know, one managed Postgres database, and bought services for the rest:

- **Payments** (e.g. Stripe): save the card at entry, which lets the bank verify it up front, and charge winners later. You never hold card numbers. Don't place an authorisation hold on every entrant's card; 30,000 pending charges for shoes most won't get is last release's complaint again.
- **A CDN with bot protection** (e.g. Cloudflare): serves the release page as a static file, rate-limits the entry endpoint, challenges suspicious clients.
- **Transactional email.**

Keep the hosted shop for fulfilment: export winners into it as orders, or as a CSV. Whether its API accepts orders paid elsewhere is an open question.

Let the database enforce the rules: unique (drop, account) for one entry per account; unique (drop, card fingerprint), which Stripe provides, so one card can't back many entries; and an idempotency key derived from the entry ID on every charge, so a retry never charges twice.

## The draw

Run it as an admin command, not a public endpoint. Freeze entries; flag duplicates (same card, same normalised address, bursts of new accounts from one network); shuffle each size's entries with a recorded random seed; walk down each list charging until the size sells out. A declined card moves to the next person, so the shuffled list is also the waitlist.

The rule that must never break is "no more successful charges than pairs". The risk is a charge that times out with its outcome unknown. Don't move to the next entrant until you know, by looking it up via its idempotency key or waiting for the payment webhook. Every call to Stripe and the email provider gets a timeout.

Publish the rules before each release: one entry per person, how duplicates are judged, that the draw is random. That is most of what makes it feel fair.

## Bots

The draw removes the speed advantage, not the incentive; resellers will make many accounts. The cheap defences are the card and address checks, plus requiring accounts to be created and email-verified a week before the window. SMS phone verification raises the bar further but costs per message; hold it in reserve if duplicates still get through. Expect to tune this every release.

## Release days

The system runs four days a year and sits idle the rest, which is when keys expire and steps get forgotten. Before each drop, rehearse on staging: a fake drop, Stripe test mode, a load test at ten times your highest expected entry rate, and a fake payment service that hangs or errors. Scale the server and database up the day before; that is where the release-day budget goes. During the window, check from outside that the page loads and a test entry succeeds, and watch entries per minute and errors.

Automate deploy and rollback from the first release, with configuration and secrets outside the code. A manual deploy done quarterly will go wrong on the day it matters.

## First slice

One fake drop end to end through the real page: one size, an entry, a draw, a test-mode charge, a confirmation email, deployed through the pipeline. Then add sizes, duplicate checks, the shop export, and admin controls (extend window, freeze, run draw). Test through the real HTTP endpoints.

## Assumptions and open questions

- "Fair" means each real person gets one equal chance. Favouring past customers would be weights in the data, not code.
- Losing entrants' addresses and phone numbers have no further use; delete them shortly after the draw.
- Confirm a pay-only-if-you-win draw is fine in the countries you sell to. It usually is, because losers pay nothing.
- When is the next drop? About three months fits this scope for two developers; much less doesn't.

## If you must keep the race

Buy a hosted waiting room (Cloudflare Waiting Room, Queue-it) rather than build one, randomise positions for everyone waiting before the start, and reserve stock with one conditional update (`available > 0`) that holds a pair for ten minutes, charging only against a reservation. It works, but it costs more on the day, bots still beat people, and an outage still loses the release.
