# Design-question ledger — drop release page and checkout

_Updated after reply 1._

### Q1 · How many people arrive at peak, and how much is for sale?
**Status:** decided
About 30,000 people in the first two minutes, 400–600 pairs, four drops a year. One app and one Postgres can carry it if each purchase attempt is one short atomic DB call.
Source: Xu, System Design Interview, ch. 1 pdf pp. 12, 15; ch. 2 pdf pp. 39–40; ch. 3 pdf p. 44; Beyer et al., SRE Workbook, ch. 12 pp. 246, 250; Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 64–68; Kleppmann, Data-Intensive Applications, ch. 1 pp. 11–13, 18 (card "Peak load and size")

### Q2 · Can it all start as one program?
**Status:** decided
Yes: one Next.js app on Vercel, Stripe for payments, Postgres on Supabase with a stock table of one row per size (the dev's choice).
Source: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90 (card "One program or many")

### Q3 · How many teams will build and change this at once?
**Status:** decided
Two developers on one codebase, so no case for splitting into services.
Source: Martin, Clean Architecture, ch. 15 pdf p. 143; Evans, Domain-Driven Design, ch. 14 pdf p. 339; Hunter, Advanced Microservices, ch. 1 p. 5; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90; Brooks, Mythical Man-Month, ch. 4 pp. 44, 47–50 (card "Teams")

### Q4 · Which part of the business is the reason to build custom software at all?
**Status:** decided
A drop that feels fair and never oversells. The hosted shop keeps everything else.
Source: Evans, Domain-Driven Design, ch. 15 pdf pp. 351, 353, 356; Forsgren et al., Accelerate, ch. 5 pdf pp. 87–88 (card "Core")

### Q5 · Which rules must never break, even briefly?
**Status:** decided (the rules); mechanism proposed in reply 1
Never hold more pairs than exist, and never take money without a live hold. Proposed mechanism: a conditional decrement (`remaining > 0`) inside `reserve_pair`, then manual capture that happens only if a conditional `held -> paid` flip succeeds. The dev hasn't confirmed the mechanism yet.
Source: Evans, Domain-Driven Design, ch. 6 pdf pp. 116–124; Kleppmann, Data-Intensive Applications, ch. 7 pp. 231–233, 247–251, 266; ch. 12 pp. 525–527 (card "Never broken")

### Q6 · What keeps piling up (abandoned holds), and what removes it?
**Status:** open
Proposed: holds expire after 10 minutes, and a pg_cron sweeper releases them every minute. `release_reservation`, the sweeper and the webhook are not written yet. Without them, pairs held by people who abandon checkout are lost for the whole drop.
Source: Nygard, Release It!, ch. 4 pp. 106–109; ch. 5 pp. 124–125, 129; ch. 7 pp. 155–156; also pp. 185, 198 (card "Things that pile up")

### Q7 · When the Stripe call fails or a request is retried, what happens?
**Status:** open (proposed in reply 1)
Proposed: the reservation id is the Stripe idempotency key; if creating the intent fails, the hold is released and the route returns `try_again`; one active hold per email.
Source: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519 (card "Slow and failed calls")

### Q8 · Who gains from attacking this (bots and resellers), and what does "fair" mean?
**Status:** open
Still to decide: first come first served, or an entry window followed by a random draw; the per-customer limit (one per email is weak); bot checks. This decides whether `reserve_pair` is a race at all, and whether the `one_pair_per_customer` index is the real limit.
Source: Adkins et al., Secure and Reliable Systems, ch. 2 pp. 20–23, 32–34 (card "Attackers")

### Q9 · When 30,000 arrive in two minutes, what gets turned away, and how?
**Status:** open
Proposed: a static release page on the CDN with the countdown in the browser, so functions are only hit on the button press. Sold-out returns 410 cheaply. A waiting room is not discussed yet. Whether the site stays up on drop day depends on this.
Source: Beyer et al., SRE Workbook, ch. 11 pp. 231, 234, 241–242; Nygard, Release It!, ch. 4 pp. 88–90, 92, 100–101; also pp. 97–98; Adkins et al., Secure and Reliable Systems, ch. 10 pp. 218–222 (card "Overload")

### Q10 · Which services can't you work without, and are they sized for the drop?
**Status:** open
Supabase and Stripe are both on the hot path. Proposed: use `supabase.rpc` over pooled HTTP rather than raw `pg` connections, and bump Supabase compute on drop day. Stripe load is bounded at roughly the stock count (~600 intents) because intents are created only after a hold succeeds.
Source: Nygard, Release It!, ch. 4 pp. 102–105; Beyer et al., SRE Workbook, ch. 2 pp. 40–41; ch. 7 pp. 136, 140–141; Adkins et al., Secure and Reliable Systems, ch. 8 pp. 171–172; ch. 4 p. 48 (card "Dependencies")

### Q11 · Does the customer need the answer now, or can the work finish later?
**Status:** open
Payment success arrives by webhook after the browser confirms. Still to decide: what the confirmation page shows while capture is pending (poll the reservation status?).
Source: Xu, System Design Interview, ch. 1 pdf pp. 25–26; Nygard, Release It!, ch. 5 pp. 141–143; also p. 40 (card "Now or later")

### Q12 · Stripe and the DB both record payment state: which copy is official?
**Status:** open
Proposed: the DB reservation status is official for stock, Stripe is official for money, and the webhook reconciles the two. Needs a check for intents that never get a webhook.
Source: Kleppmann, Data-Intensive Applications, ch. 11 pp. 452–454, 457–463; ch. 5 pp. 168–174 (card "Copies and the official record")

### Q13 · How will you see, from outside, that the drop is working while it runs?
**Status:** open
Not discussed beyond a suggestion to load-test a staging copy before the drop. With four drops a year there is no learning in production.
Source: Nygard, Release It!, ch. 13 pp. 230–232; also pp. 25, 31, 82; Beyer et al., SRE Workbook, ch. 2 pp. 21, 24–25; ch. 5 p. 86; Xu, System Design Interview, ch. 1 pdf p. 26 (card "Seeing it work")

### Q14 · How much downtime is acceptable, and what does it cost?
**Status:** open
Not discussed. Likely answer: downtime in the drop window costs the quarter's release, and outside it barely matters, so effort should go to the drop window.
Source: Xu, System Design Interview, ch. 1 pdf pp. 9–10, 12–13, 16, 22–24; ch. 2 pdf p. 38; Nygard, Release It!, ch. 13 pp. 229–230; Beyer et al., SRE Workbook, ch. 2 pp. 19–20, 37–38; ch. 3 p. 59; ch. 12 pp. 257–258 (card "Downtime")

### Q15 · Must the system keep sensitive or personal data, and for how long?
**Status:** open
Card data stays with Stripe Elements. The DB stores email, and later a shipping address. Retention not discussed.
Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463 (card "Sensitive data")
