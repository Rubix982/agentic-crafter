I'd change one thing before anything else: run each release as a **draw instead of a first-come race.**

**Buy or build?** Price two ready-made options before you commit two developers. One is a draw (raffle) app on your current shop platform. The other is a virtual waiting room such as Queue-it in front of a checkout built for high traffic (Shopify Plus starts at roughly $2,300/month).

**Main recommendation: a draw, not a race.** This is my own judgement; none of the design cards covers it. First-come-first-served caused all three of your problems. Everyone arrives in the same two minutes, stock checks collide with each other, and the fastest client wins, which means bots.

1. Entry opens at the announced minute and stays open 30–60 minutes. To enter, a customer signs in, picks a size, gives an address and saves a card in Stripe's hosted fields. Nothing is charged at this point.
2. When entry closes, one batch job removes duplicate entries (same card fingerprint, address, email or phone). It shuffles each size using a random seed that you log, picks winners up to the stock count and keeps the rest as a waitlist.
3. Winners are charged. If a charge fails or needs 3-D Secure, that person gets a 24-hour payment link, then the pair goes to the next person on the waitlist. Everyone gets an email with the result.

30,000 entries in 30 minutes is about 17 small database writes a second. One app and one Postgres database, scaled up for the day, handles that. Bots lose their speed advantage and would need many real cards and addresses.

**What the cards add**

- **Overselling.** Kleppmann says selling first and apologising later is a business decision, and often an acceptable one (*Designing Data-Intensive Applications*, p. 527). But you can't restock a limited run, and the apology is what angered people. So: nobody is charged without a pair set aside for them. If you keep first-come, reserve stock before payment with one atomic `UPDATE … SET remaining = remaining - 1 WHERE size = ? AND remaining > 0`. Don't read the count and then write it back in ORM code (pp. 243–244). Expire reservations after about 10 minutes.
- **The spike.** A retailer that announced an exact opening time went down within sixty seconds (*Release It!*, p. 88). Serve the release page as a static page from a CDN. Run the drop on servers separate from your main shop (p. 119). When you're full, answer quickly with "try again" rather than slowly (p. 100). Load-test far beyond 30,000: Pokémon GO tested at 5× its most optimistic estimate and got about 50× (*SRE Workbook*, p. 231).
- **CDN caching.** Mark entry and account pages `Cache-Control: private`. In 2015 a CDN setting at Steam served about 34,000 users' account pages to other people (Valve).
- **Payments.** Stripe's hosted card fields keep you on the simplest card-security assessment (PCI SAQ A). Keep third-party scripts off that page (Stripe's PCI guide; OWASP). Check the signature on every Stripe webhook and ignore event IDs you've already processed; events can arrive in any order (Stripe docs).
- **Email.** 30,000 result emails is over Gmail's 5,000-a-day threshold, so set up SPF, DKIM and DMARC for your sending domain (Google's sender guidelines).
- **Release day.** Rehearse a fake drop with staff a week before (*SRE Workbook*, p. 193). Don't deploy that day. Have simple emergency switches ready, such as extending the entry window or showing a static "paused" page (p. 185). Open entry by the server's clock, not the browser's (DDIA, p. 290).

**Left out on purpose:** microservices, multiple regions, splitting the database, gradual rollouts, uptime-target alerting and an on-call rotation. For four days a year, none of these is needed.

**Open questions**
1. Draw or race: your decision, and everything above depends on it.
2. Strict stock limit or apologise later: I recommend strict (DDIA, p. 527).
3. How long should entry stay open, and must accounts exist before the announcement? This trades customer friction against bots.
4. Save the card, or place a temporary hold on it at entry? Holds show as pending charges on every entrant's card, which is close to your old complaint.
5. Do you sell to EU buyers? If so you need data processing contracts with your vendors, and you should delete non-winners' data (GDPR Art. 28).
6. Buy or build.

**Not covered by the cards:** how to make a draw demonstrably fair, matching duplicate identities to catch bots, and charging saved cards later under EU Strong Customer Authentication rules.

**Checked:** I re-read *Release It!* p. 88, DDIA p. 527 and *SRE Workbook* p. 231 in the books themselves. The other citations rely on earlier quote checks recorded with the cards.