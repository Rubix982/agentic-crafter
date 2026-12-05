## Main design decisions and trade-offs

**1. How pairs are allocated**
- **First come, first served:** Exciting, but it rewards bots and fast connections, and it squeezes all the traffic into a few seconds.
- **Random queue at the start time:** Keeps the drop moment and shuffles early arrivals. You still need a site that can survive the spike.
- **Timed draw:** The fairest option, and it spreads traffic over the entry window. It has less adrenaline, and some winners' payments will fail.

**2. When to charge**
- **Charge at checkout with no reservation:** This is how people got charged for shoes you didn't have.
- **Reserve a pair, then pay within a time limit:** Prevents overselling, but you need logic to expire and release unpaid reservations.
- **Save the card, charge only winners:** Nobody pays for nothing. Some later charges will be declined or need the bank's extra verification step (3-D Secure).

**3. Where stock is tracked**
- **Redis:** Fast, but it's another system to run.
- **Postgres with conditional updates:** 600 pairs is tiny, and Postgres is reliable and familiar. Choose this.

**4. Bot defense**
- **CAPTCHA (e.g., Cloudflare Turnstile):** Cheap, but only stops lazy bots.
- **Phone-verified accounts:** Costs bots real money and adds only mild friction for people.
- **Removing duplicates** by card, phone and normalized address: The most effective option, but it needs time between entry and allocation. That favors a draw.

**5. Build vs. buy**
With two developers, buy payments (Stripe), CAPTCHA, SMS verification and any waiting room. Build only allocation and orders.

## Recommendation: a timed draw

Keep the announced minute, but make it the moment entry opens, not the moment stock runs out. The cost is that customers get "you won" instead of buying instantly. Sneaker buyers know this format from Nike's SNKRS draws.

1. **Enter (e.g., a 30-minute window):** The customer verifies a phone number, picks a size, passes Turnstile and saves a card with a Stripe SetupIntent, which doesn't charge it. Host the release page as static files on a CDN. Run the entry API on serverless functions or a couple of containers, with managed Postgres. 30,000 entries over 30 minutes is about 17 per second, which is easy even with a burst at opening.
2. **Draw:** After entry closes, remove duplicates (one entry per phone, card and address). Then shuffle the entries for each size using a recorded random seed. Pick exactly as many winners as you have pairs in each size, plus an ordered waitlist.
3. **Charge:** Charge winners' saved cards with Stripe idempotency keys, so a retry can never charge someone twice. If a card is declined or needs verification, send a payment link valid for about 12 hours. If it expires, offer the pair to the next person on the waitlist. You only ever charge for pairs that exist, so overselling can't happen.
4. **Confirm:** Email everyone, winners and non-winners. Publish the number of entries and pairs per size. Being open about the numbers is a big part of feeling fair.

## If you must keep a live drop

Use a hosted waiting room that shuffles everyone who arrives before the start time (e.g., Queue-it, or Cloudflare Waiting Room; check which plan includes random ordering). Let people through in batches sized to the remaining stock. Reserve a pair in a single database statement when someone picks a size:

```sql
UPDATE stock SET available = available - 1
WHERE sku = $1 AND available > 0 RETURNING sku;
```

- Hold the pair for 10 minutes.
- Create the Stripe payment only after the hold exists.
- Confirm the order only when Stripe's webhook reports a successful payment.
- Run a background job that releases expired holds and automatically refunds any payment that arrives after its hold expired.

Expect bots to do better here than in a draw.

## Operations

- **Release days:** Pay for higher tiers only on those days. Scale up the database in advance, raise the function concurrency limits and turn on the waiting room.
- **Testing:** Load-test at three times last release's turnout (e.g., with k6). Before each release, have staff do a full rehearsal using Stripe's test mode.
- **Admin screen:** Build one that cancels suspicious orders and offers those pairs to the waitlist.

## How this fixes last release's problems

- **Site went down:** The page is static on a CDN, and traffic is spread out or held in a queue.
- **Charged for missing shoes:** Customers are only charged for pairs already set aside for them.
- **Bots:** Duplicates are removed before anyone wins.