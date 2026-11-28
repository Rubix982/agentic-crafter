# Design-question ledger

_Updated after reply 1._

### Q1 · Which part of the business is the reason to build custom software at all?
**Status:** decided
The drop itself: a release page and checkout that doesn't oversell, stays up and feels fair. The regular store stays on the hosted platform.
Source: Evans, Domain-Driven Design, ch. 15 pdf pp. 351, 353, 356; Forsgren et al., Accelerate, ch. 5 pdf pp. 87–88 (card "Core")

### Q2 · Roughly how many requests at peak, reads per write, and how much stored data?
**Status:** open
About 30,000 people in the first two minutes for 400–600 pairs. One Supabase Postgres reached through supabase-js/PostgREST is probably enough; unconfirmed until `reserve_pair` is load-tested at a few thousand requests per second.
Source: Xu, System Design Interview, ch. 1 pdf pp. 12, 15; ch. 2 pdf pp. 39–40; ch. 3 pdf p. 44; Beyer et al., SRE Workbook, ch. 12 pp. 246, 250; Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 64–68; Kleppmann, Data-Intensive Applications, ch. 1 pp. 11–13, 18 (card "Peak load and size")

### Q3 · Which rules must never break, even briefly, and which can be fixed afterwards?
**Status:** decided
Never sell more pairs than stock, and never charge anyone without a held pair. Enforced by an atomic conditional decrement (`remaining > 0` plus a check constraint) and manual capture only while the reservation is still `held` and unexpired.
Source: Evans, Domain-Driven Design, ch. 6 pdf pp. 116–124; Kleppmann, Data-Intensive Applications, ch. 7 pp. 231–233, 247–251, 266; ch. 12 pp. 525–527 (card "Never broken")

### Q4 · When a call to Stripe hangs or fails, what happens, and is retrying safe?
**Status:** decided
A Stripe failure in the checkout route releases the hold; the PaymentIntent idempotency key is the reservation id; capture or cancel is decided in the webhook, keyed on reservation status.
Source: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519 (card "Slow and failed calls")

### Q5 · What keeps piling up while the system runs, and what removes or limits it?
**Status:** decided (hold length open)
Abandoned holds. They expire after 10 minutes and a per-minute sweeper releases the stock and cancels the PaymentIntents. The 10-minute length is a guess.
Source: Nygard, Release It!, ch. 4 pp. 106–109; ch. 5 pp. 124–125, 129; ch. 7 pp. 155–156; also pp. 185, 198 (card "Things that pile up")

### Q6 · Who would gain from attacking this system, and what would they want? (bots / fairness)
**Status:** open
Resellers' bots want the pairs. "Fair" is not yet defined (per-person limit, randomized queue, pre-drop draw). Whatever is chosen plugs in before `reserve_pair`, so the checkout route and whether customers need accounts depend on it.
Source: Adkins et al., Secure and Reliable Systems, ch. 2 pp. 20–23, 32–34 (card "Attackers")

### Q7 · When far more traffic arrives than planned, what gets turned away, and how?
**Status:** open
Currently all 30,000 hit the release page and checkout route directly. A waiting room admitting batches was suggested; not decided. Ties into Q6.
Source: Beyer et al., SRE Workbook, ch. 11 pp. 231, 234, 241–242; Nygard, Release It!, ch. 4 pp. 88–90, 92, 100–101; also pp. 97–98; Adkins et al., Secure and Reliable Systems, ch. 10 pp. 218–222 (card "Overload")

### Q8 · Can it all start as one program, or must some part run or ship separately now?
**Status:** decided
One Next.js app on Vercel, Stripe for payments, Supabase Postgres (stock table, one row per size, plus a reservations table).
Source: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90 (card "One program or many")

### Q9 · How will you see, from outside, that each key feature works in production?
**Status:** open
Only a pre-drop load test has been suggested; nothing yet on watching reservations, captures and errors live during the drop minute.
Source: Nygard, Release It!, ch. 13 pp. 230–232; also pp. 25, 31, 82; Beyer et al., SRE Workbook, ch. 2 pp. 21, 24–25; ch. 5 p. 86; Xu, System Design Interview, ch. 1 pdf p. 26 (card "Seeing it work")
