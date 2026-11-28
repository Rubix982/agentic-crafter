# Drop checkout: design recommendation

## In short

Don't build a faster race; build a draw. Open entries at the announced minute and keep them open for a fixed window (I'd start with 30–60 minutes). Each verified customer enters once, for one size, with a card already saved. When the window closes, a script shuffles each size's entries and charges them in that order until stock runs out. Everyone else is told they missed out and is never charged.

That choice removes most of the hard problems. Arriving first no longer helps, so the spike flattens and bots lose their speed advantage. Overselling can't happen, because one program allocates stock, after the window, one entry at a time. And if the site struggles for five minutes, you extend the window and nobody is worse off.

The rest can stay small: one web app, one Postgres database, a CDN in front, and your payment processor (I'll assume Stripe).

## Assumptions

- Plan for 100,000 people next time, with up to ~1,000 requests a second at opening.
- About 500 pairs across ~10 sizes.
- The hosted shop stays for everything else; this system only handles drops and passes winning orders to fulfilment.

One app server and one managed database carry that, as long as the release page is static. Between drops traffic is near zero, so run small and scale up the day before.

## The pieces

1. **Release page.** Static HTML on a CDN: product, sizes, countdown, rules. Refreshing it costs you almost nothing.
2. **Accounts, made before drop day.** Email, SMS-verified phone, shipping address, and a card saved with Stripe (you store a token, never card numbers). Sign-ups close a few hours before the drop. This moves the slow, failure-prone steps (SMS, card checks, 3-D Secure) off the busy minute.
3. **Entry.** A logged-in customer picks a size and presses one button: one database insert, with unique constraints allowing one entry per account, phone, card fingerprint and normalised address. Confirmation: "You're entered. Results at 14:00."
4. **Draw.** A script a person runs after the window closes. It removes flagged entries, shuffles each size using a recorded random seed, then walks down the list: reserve a pair, charge the saved card, mark the order paid. If the charge fails, the pair goes back and the next person gets it. Only this script touches stock, one entry at a time, so there is no race to get wrong.
5. **Notify and hand off.** Email everyone their result; send orders to your shop or fulfilment by API or CSV. Translate at that boundary instead of shaping your data around the shop platform's.

## What must never break

- **No charge without a pair:** guaranteed by the draw design.
- **No double charge:** every charge carries an idempotency key equal to the entry ID, so re-running a crashed draw is safe.
- **Reconcile after every drop:** successful charges = paid orders = stock allocated. Refund any mismatch before shipping.

The fairness rules (one entry each, any loyalty weighting) are policy and will change, so keep them in the draw script's config, not the schema.

## Bots

You can't eliminate them, but you can make each extra entry expensive: one entry per verified phone, card and address; accounts made before drop day; a bot check (e.g. Cloudflare Turnstile) on sign-up and entry; rate limits at the CDN. Before each draw, remove obvious clusters, such as one address written ten ways or sequential emails. Since speed no longer wins, bots lose most of their value. Publish the rules so customers can see why it's fair.

## Security and data

Expect resellers wanting extra entries, and card testers drawn to the card-saving form; use Stripe's fraud screening and rate-limit it. Restrict running the draw, changing stock and issuing refunds to named admins, and log them. You'll hold names, phones and addresses for tens of thousands of people, so set a retention period for non-winners' data.

## Release day

- Load test entry at 3× expected peak a week before; freeze deploys 48 hours before.
- One dashboard: entries per minute, errors, database connections, plus an outside check submitting a test entry every minute.
- A switch to extend the window and show a banner: your main recovery tool.

## Decisions for you

- **Draw or first-come-first-served?** If the "be there at 10:00" moment is central to the brand, keep it: a managed waiting room in front (Queue-it, Cloudflare Waiting Room) that randomises everyone who arrived before opening, then a ten-minute reserved pair while each person pays, charging only against a reservation. It works, but costs more, has more moving parts, and bots still race.
- Window length and when results go out.
- Whether past customers get extra weight.
- Saved card vs. authorisation hold at entry. A hold guarantees the money but ties up funds on tens of thousands of cards for people who mostly lose. Charging winners' saved cards is kinder; some charges will fail, and the draw just moves down the list.

## First slice

Accounts, entry, draw and emails, end to end in Stripe test mode, with automated deploy and rollback and configuration in git. Run a fake drop of 50,000 synthetic entries through the real endpoints, then a real low-stakes drop (a T-shirt run) before the next shoe. This is the system you keep and grow.
