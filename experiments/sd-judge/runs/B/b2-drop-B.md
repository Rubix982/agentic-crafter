I'd make one change before anything else: **run a draw instead of a race at a set minute.** The cards and books below back this up. Of the passages I relied on, I re-read Release It! p. 88, DDIA p. 527 and the SRE Workbook p. 231 in the original books. The rest, including the Stripe and Google documents, rest on earlier recorded checks.

**0. Check what you can buy first.** There are two ready-made options. One is a raffle app on a mainstream shop platform, for roughly tens of dollars a month. The other is a hosted waiting room (Cloudflare Waiting Room, Queue-it) in front of your current shop, for hundreds of dollars a month or more. Get current quotes. The books disagree here. Evans finds ready-made parts "usually not worth the trouble" (DDD, p. 356). Accelerate says to build in-house only what sets you apart (p. 88). Whether the drop is your edge is your call.

**1. A draw, not a race.** You had 30,000 people for 500 pairs, about 60 to 1. A race at a set minute rewards the fastest clients, which means bots, and it packs all the load into two minutes. Instead:
- Open entries for 24–48 hours, one per person.
- After entries close, draw at random within each size.
- Charge the winners and tell everyone else.

30,000 entries over a day is under one request a second. That removes the spike, the bots' speed advantage and the overselling in one move.

**2. Never charge without a pair.** Last time you effectively charged first and apologised afterwards. Kleppmann: "Whether the cost of the apology is acceptable is a business decision" (DDIA, p. 527). Your customers have answered that it isn't.
- The draw picks exactly as many winners per size as you have stock. It runs as a single job, so two buyers can never get the same pair.
- Card details are typed into Stripe Checkout or Elements. Card numbers never reach your servers, which keeps you on the shortest PCI questionnaire (SAQ A).
- Save the card at entry. Charge winners with one idempotency key per pair won, so a retry can't charge twice (Stripe; DDIA p. 517).
- If a charge fails, the winner gets a payment link with a deadline. After that, the pair goes to the next name drawn.
- Webhooks: check the signature, record processed event IDs and don't assume events arrive in order.

**3. One entry per person.**
- Require an account with a verified email, plus a CAPTCHA when entering.
- Before the draw, remove duplicates by card and by normalised shipping address.

Criminals take the cheapest route (Building Secure and Reliable Systems, p. 23). A draw makes speed worthless, so bot operators have to buy real cards and addresses instead. Use email rather than SMS codes. A form that sends texts invites SMS pumping fraud (Twilio).

**4. Static and separate.**
- Serve the release page as static files from a CDN.
- Run the drop app apart from your main shop, so an overload can't take the store down with it.

One electronics retailer emailed an Xbox preorder with the exact opening time and a link that skipped its CDN. The site was down within sixty seconds (Release It!, p. 88). Mark entry and account pages `Cache-Control: private`. Steam once showed about 34,000 users' pages to strangers after a rushed caching change (Valve, 2015). When overloaded, refuse quickly rather than slowly (Release It!, p. 100).

**5. Release days.**
- **Load test far above your estimate.** Niantic tested at 5× its most optimistic estimate and got nearly 50× (SRE Workbook, p. 231).
- **Rehearse.** With only four drops a year, run a small test drop the week before. Freeze deploys for the last few days and have both developers on hand.
- **Email.** Sending 30,000 result emails puts you above Gmail's 5,000-a-day threshold. That means SPF or DKIM, DMARC, and a From domain that matches them.
- **Spending.** Cloud budget alerts don't cap spend, and they can arrive hours late.

**If you keep the race:**
- A waiting room that admits people at a fixed rate.
- Stock taken with one atomic `UPDATE … WHERE remaining > 0` (DDIA, p. 243).
- A 10-minute hold before payment, released when it expires.

**Left out on purpose:** multiple regions, microservices, sharding, canary releases and uptime targets. They don't fit four short events a year.

**Open questions**
- **Draw or race:** open. Everything above depends on it.
- **Buy or build:** open. Evans and Accelerate disagree.
- **Rules for "one per person"** (how old the account must be, card, address): open. Stricter rules stop more bots but add friction for real fans.
- **Charge the saved card, or send a payment link:** open. It depends on how often your customers' banks require 3-D Secure confirmation.

**Not covered by the cards:** bot-detection vendors, how Stripe identifies the same card across entries, and the law on prize draws where you sell.