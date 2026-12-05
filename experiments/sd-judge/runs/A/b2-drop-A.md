## Run a draw instead of a race

You have about 500 pairs and 30,000 buyers. When the drop is first-come-first-served at a set minute, the fastest buyer wins, and bots are faster than people. That same rush is also what took your site down. More servers won't make a race fair, so change how the drop works.

**How it works:**
1. **Entry window.** Entries open at the announced minute and stay open for 24 hours or more. The customer verifies their email, picks a size, enters a shipping address and saves a card through Stripe. The card is checked but not charged.
2. **Draw.** After entries close, randomly pick as many winners for each size as you have pairs, plus a ranked waitlist.
3. **Charge winners** using the saved card. If a charge fails, move to the next person on the waitlist.
4. **Tell everyone the result.** Winners get a confirmation and everyone else gets a "not this time" email.

**Why this fixes all three problems:**
- **No crash:** being first gives no advantage, so traffic spreads out, and each entry is a single small database write.
- **No overselling:** you only charge someone after a specific pair has been assigned to them.
- **Bots lose their edge:** speed doesn't matter. What counts is unique people, and you can check for that.

## Limiting bots to one entry per person
- Allow one entry per card (Stripe gives each card an ID you can compare), per cleaned-up shipping address, per email and per phone number. Enforce this with database unique constraints, not just app code.
- Add Cloudflare Turnstile, a free bot check, to the entry form, and limit how many requests one IP address can send.
- Before the draw, look for suspicious groups: address variants like "Apt 1" and "#1", throwaway email domains, or many entries from one IP. Remove them, and say publicly that you do this. Bots can use disposable cards, so layering these checks is what makes it work.

## Architecture (about 3–5 weeks for two developers)
- **Release page:** a static site on a CDN (Cloudflare Pages, Netlify or Vercel). 30,000 visitors cost almost nothing.
- **API:** serverless functions or one container, with three endpoints: create entry, Stripe webhook and admin draw.
- **Database:** managed Postgres, which handles 30,000 writes in a few minutes easily.
- **Payments:** at entry, Stripe saves and checks the card (SetupIntent). At the draw, it charges winners without them present (off-session PaymentIntent). Use idempotency keys so a retry can never charge someone twice. If a winner's bank requires extra authentication (common in Europe), email them a payment link with a deadline.
- **Draw:** a script that a person runs. It uses a secure random number generator, writes the results in one database transaction and keeps a log. Publish the entry counts and winners per size afterwards, because openness is part of feeling fair.
- **Email:** a sending service (Postmark, Resend or SES) with a queue, so the bulk "not this time" emails go out over time.
- **Fulfillment:** export winners to your current shop or fulfillment tool instead of rebuilding it.

On release days, upgrade the database tier and serverless limits temporarily, keep both developers on call and have a "pause entries" switch.

## If you must keep first-come-first-served
You would need:
- A **virtual waiting room** (Queue-it or Cloudflare Waiting Room) that puts everyone who arrives before the start in random order.
- **Atomic stock holds:** `UPDATE stock SET remaining = remaining - 1 WHERE size = $1 AND remaining > 0`, held for 10 minutes.
- **Charges only against a held pair**, with a background job that returns expired holds to stock.

This can work, but it's harder to build and test and costs more. It's also still a race that bots tend to win. I'd only do it if an instant "you got them" moment really matters to your brand.

## Before the first real drop
- Load-test the entry endpoint at three times the traffic you expect (k6 is a good tool).
- Do a full staff test run with Stripe in test mode.
- Run one real, low-stakes draw first, such as a T-shirt.