# E-052 results · inferring funded companies' architectures from public pages (T-031)

_2026-12-05. Design: [design.md](design.md), frozen in 2c4877e, with two deviations recorded before the material they changed was read (a7a141c, c2be816). No billed calls: $0._

**The stop rule fired.** The design needed at least five VC-funded application companies whose own engineers published a whole-system architecture write-up dated 2026-07-01 or later (after the answering model's training cutoff), naming at least 8 components. None was found:

| Route | Screened | Qualified |
|---|---|---|
| Web search: 6 fixed and 10 extra queries | about 30 candidate pages | 0 |
| engineeringblogs.xyz front page (406 feeds) | 300 newest posts | 0 |
| Hacker News search API: stories since 2026-07-01, 20+ points, architecture-style titles | 94 stories | 0 |

What did turn up after the cutoff, and why each was out:
- **Infrastructure vendors writing about their own systems** (a database, a streaming platform, a CDN, a notification service, an application runtime). Excluded by criterion 3: their docs already describe their internals.
- **One-component posts** (a realtime layer, a filesystem for an agent, a proxy). Fail criterion 2.
- **Vendor case studies about a customer** (for example a database vendor's write-up of a fintech's analytics pipeline). Written by the vendor, and about one slice of the system.
- **Older write-ups** (2025 or before July 2026), which the answering model may have read in training.

The screen log with names and reasons is kept locally (`selection.json`, gitignored, as the user chose for company-specific material).

**What this says.** Funded application startups rarely publish how their whole system is built, and the few who do are hard to find within months of publication with a web-search tool, an engineering-blog aggregator or Hacker News. A test scored against companies' own post-cutoff write-ups is therefore not feasible at six companies with these sources. Diagrams inferred for funded companies stay unchecked unless the ground truth comes from somewhere else: older write-ups with the company's name removed from the pages, or people who know the system.

**Limits.** The search tool covers recent pages thinly; a paid news or search API, or a longer wait for indexing, might find candidates these routes missed. The screen was applied by the card author.

# E-053 results · older write-ups, name-stripped pages (T-031)

_2026-12-05. Design: [design-e053.md](design-e053.md), frozen in 18b28d4. No billed calls: $0._

**The stop rule fired again.** The Hacker News search API returned 548 stories from 2023-01-01 to 2026-12-05 with 50 or more points and an architecture-style title (391 after dropping news, academic and social-media domains). Read newest first, at most one could meet the criteria, against five needed:
- one subsystem of a company that sells infrastructure for AI agents (2026), unverified;
- a game studio's whole-system post (2024), but the studio was acquired and has no venture round since 2025;
- one-component posts from small companies (an app generator, a Swift interpreter);
- infrastructure vendors (a PaaS, a tunnelling service, a JavaScript runtime and registry);
- a cloud vendor's post about two other companies' systems (not their own engineers).

Only 7 stories since 2023 with "how we built" in the title reached 50 points. Whole-system write-ups by funded application companies are rare in either period, so ground truth for this test has to come from a source other than such write-ups.

# E-054 results · stacks inferred from public pages, scored against job postings (T-031)

_2026-12-05. Design: [design-e054.md](design-e054.md), frozen in 09f8f9c. Spent $0.05 (nine extraction sessions); no answers or scorings were run._

**The stop rule fired.** Of 1,163 eligible YC companies (Winter 2025 to Fall 2026 batches, active, not developer tools or infrastructure), the first 60 in the seeded order were screened:

| Step | Companies |
|---|---|
| Engineering postings found (Ashby 4, Greenhouse 1, YC jobs page for the rest) | 14 of 60 |
| ...and at least two site pages for the pack | 9 |
| ...and postings naming at least 8 technologies | **2** (12 and 14 technologies) |

Six were needed. The other seven checklists held 0 to 7 technologies; three postings of 230 to 707 words named none ("you'll work across the entire engineering stack"). The extraction was checked by reading one of the empty postings: it does not name its stack.

**What this says.** Companies one or two years past their YC batch mostly have one or two engineering openings, and those postings describe the role, not the stack. Job postings are a usable ground truth only for larger companies.

Scripts (`pick.py`, `probe.py`, `extract.py`, `build_pack.py`, `run.py`, `score.py`, `common.py`) are kept for a rerun on a different population; the screen log and postings stay local.

# E-055 results · stacks inferred from public pages, scored against job postings, larger YC companies (T-031)

_2026-12-05. Design: [design-e055.md](design-e055.md) (frozen ddd9eb4; postings cap recorded before extraction, 1d18723); inputs hashed before any answer ([frozen-inputs-e055.sha256](frozen-inputs-e055.sha256), b6ae37a). Cost $16.97 (including E-054's $0.05); the user raised the cap from $15 to $17.50 when it was reached with 14 scorings left._

Ten YC companies (active, hiring, 50+ staff, not infrastructure), the first ten in the seeded order whose engineering postings name 8 or more technologies (8 to 30; first 14 extracted). Each company's architecture was inferred three ways by Opus 5.5, and each answer, plus a fixed generic startup template, was scored blind by Opus 5.5 against the technologies named in the company's postings.

| Condition | Recall (frozen judge, 1 / 0.5 / 0) | Strict name match (secondary) | Technologies named | Share confirmed by postings | Contradicted claims |
|---|---|---|---|---|---|
| T2 template (same text for all) | **0.477** | 0.367 | 31.0 | 0.20 | 6 |
| N name and one-liner only | 0.429 | 0.363 | 27.7 | 0.25 | 2 |
| C pages and system-design brain | 0.333 | 0.244 | 19.4 | 0.22 | 3 |
| A company's public pages | 0.307 | 0.213 | 18.6 | 0.21 | 1 |

1. **Prediction 1 fails.** Pages minus template: −0.169 (pages lower for 7 companies, higher for 2). The technologies in a diagram inferred from a company's public pages are less of its real stack than a generic React, Python, Postgres and AWS default.
2. **Prediction 2 fails.** The name alone (0.429) beat the pages by 0.122 and was lower for only 1 of 10 companies. The model knows something about these older companies, and reading their pages narrowed the answer to fewer technologies (18.6 against 27.7) without raising the share confirmed.
3. **Prediction 3: no measurable difference.** Brain minus pages: +0.025, within ±0.05, with 3 contradictions against 1.

A possible reason, not tested: product pages show what a company offers and integrates with (payment rails, CRMs, partner APIs), while engineering postings name the internal stack; the pages pull the answer toward the first.

**Checks.** Two checklists were read against their postings by hand (8 and 14 items): every item is in the postings and no named technology was missed; 3 of the 22 items (REST twice, JSON) are styles or formats the rule would have left out. The name-only sessions made no web searches or fetches (24 refused shell commands). One pack held null bytes from a fetched page; they were stripped when sending, and the run resumed from that company.

**Limits.** Ten companies, one answer each. Postings name what a company hires for, not everything it runs, so an answer can be right about technologies the postings omit (the low confirmed shares, 0.20 to 0.25, are a floor, not a precision). The scorer, extractor and answering model are all Claude models. Boxes only: services and data flows were not scored.

# E-056 results · what ten funded companies sell, and the capabilities to build it (T-032)

_2026-12-05. Design: [design-e056.md](design-e056.md), frozen in 489eaa6 before any analysis was written. Inline, no billed calls: $0. The analyses and the per-section marks stay local (named companies)._

For each of the ten E-055 companies, an analysis was written from marketing pages only (docs pages held back by `marketing.py`): what it sells, who buys, how it earns, its edge, a capability map (Mermaid) with build, buy or partner and difficulty, and the view for a new entrant. Each map was then checked against the company's own docs: the API reference's resource groups where public, else the help centre's top-level categories, excluding pages about the docs themselves (authentication, errors, getting started).

| Company | Source of sections | Sections | Covered by the map | Coverage |
|---|---|---|---|---|
| co1 | help centre | 5 | 4 | 0.80 |
| co2 | API reference (seen before writing; not counted) | 6 | 4 | 0.67 |
| co3 | help centre | 8 | 6 | 0.75 |
| co4 | API reference | 8 | 5 | 0.62 |
| co5 | API reference | 16 | 10 | 0.62 |
| co6 | help centre (API docs behind a bot check) | 12 | 8 | 0.67 |
| co7 | none public | – | – | unchecked |
| co8 | API reference | 9 | 8 | 0.89 |
| co9 | none public | – | – | unchecked |
| co10 | API reference | 59 | 41 | 0.69 |

**The prediction holds, narrowly.** Mean coverage over the seven checked companies is 0.72 (median 0.69), against a bar of 0.70. One section mark at one company moves the mean by about 0.03, so the margin is smaller than one judgment call.

**What the maps missed.** Three kinds: supporting and admin features (forms, assets, custom fields, audit logs, templates, settings sections); workflow features around the core (tasks, calendars, reports, surveys, referrals, source tracking); and side products that the main marketing pages did not show (car rentals and a travel concierge for one company, cars and identity for another). The core capabilities each company sells were all in the maps. One inferred point was confirmed by the docs: a company that does not mention reselling on its marketing pages has a docs section on its "billing partner model" with each cloud provider, as its map had guessed.

**What this says.** Marketing pages are enough to map what a company sells and the main capabilities behind it, which E-055 showed they are not for its technologies. To plan a build in full, add the docs or help centre: they list the supporting features a marketing page leaves out.

**Limits.** One author wrote the analyses and marked the sections; the marks are listed per section in the local file `sources/docs-marks.json`. Docs list what customers integrate with or ask about, not everything a company runs. Seven companies checked.

# E-057 results · capability map to system definition with both brains, one-company pilot (T-033)

_2026-12-05. Design: [design-e057.md](design-e057.md), frozen in a1fe114; the 40-point brainstorm was hashed and pushed before any card was read ([frozen-brainstorm-e057.sha256](frozen-brainstorm-e057.sha256), 08d856c). Inline, no billed calls: $0. The system definition stays local (named company)._

For co2 (the travel-selling API), 40 design points were brainstormed from its capability map and API scope, then checked against 34 system-design cards and 8 coding-styles cards opened after one full read of the system-design index (430 cards) and the coding index (38). Every card opened was used.

| Mark | Points | Examples |
|---|---|---|
| Sharpened | 29 | webhooks must refuse customer URLs pointing into the platform's own network; card numbers arriving through the API mean the full PCI assessment; a balance debit needs serializable isolation; booking uptime cannot exceed the airlines'; only mock types you own |
| Confirmed | 5 | modular monolith with two parts extracted early; saga instead of distributed transactions; typed results for expected supplier failures |
| Changed | 1 | offers kept only in a cache → stored durably until expiry, since a booking refers to them and re-searching costs money and may change the price |
| No matching card | 5 | reference-data sync, servicing flows, settlement, canary per connector, SDK generation |
| **Added from cards** | **5** | airport-local flight times stored with their zone; a pending-order API for slow airline bookings; one retry layer with deadlines; purge jobs and a reporting store from release 1; a synchronous replica so a failover cannot lose a booking the airline holds |

One first mark was reversed while working: the ledger point looked "changed" by the card on the core domain (buy generic parts), then the card on generic parts said that where a formal model exists (accounting) one implements its subset, which the brainstorm had proposed, so it was marked sharpened.

**Prediction: between the two frozen branches.** One decision changed (the first branch's condition), but the cards added 5 points to 40, one per eight, below the bar of one per five and above the floor of one per ten. E-016 (a blank brief) had 11 added to 41. A possible reason, not tested: starting from a checked capability map and an API reference leaves fewer gaps for the cards to fill, so they sharpen more (29 of 40 here, 22 of 41 in E-016) and add less.

**Limits.** One company; the same author brainstormed, chose the cards, marked and wrote, so this is not blind; the counts say what the cards did, not that the design is better. Reading the index and 42 cards cost roughly 40,000 tokens of context.

# E-058 results · system definitions for nine companies, paid sessions with both brains (T-033)

_2026-12-05. Design: [design-e058.md](design-e058.md), frozen in 08481c0. Seven of nine sessions ran before the $12 cap stopped the run (sessions cost $1.54 to $2.00, above the $1 to $1.50 expected); total $12.56. Two companies (co9, co10) are not done. Outputs stay local._

Counts as reported by each session (one JSON line at the end of its output):

| Company | Brainstormed | Sharpened | Confirmed | Changed | No card | Added | Cards opened | Cost |
|---|---|---|---|---|---|---|---|---|
| co1 | 40 | 32 | 5 | 2 | 1 | 25 | 80 | $1.67 |
| co3 | 40 | 31 | 5 | 4 | 0 | 11 | 80 | $1.95 |
| co4 | 40 | 30 | 5 | 2 | 3 | 12 | 90 | $1.54 |
| co5 | 40 | 32 | 4 | 2 | 2 | 19 | 94 | $2.00 |
| co6 | 40 | 31 | 2 | 2 | 5 | 20 | 102 | $1.98 |
| co7 | 40 | 29 | 7 | 3 | 1 | 7 | 87 | $1.71 |
| co8 | 38 | 26 | 7 | 4 | 1 | 14 | 95 | $1.71 |

**Prediction holds, and the last two companies cannot change it.** Median added per point brainstormed is 0.37 (14 of 38), against a bar of 1/8; the lowest is 0.175. Every one of the seven reports at least one changed decision (bar: six of nine).

**Spot check** (two companies drawn with `random.Random("E-058")`: co5 and co3). All six changed decisions were compared with the cards the sessions named, and every one is supported by its card: checkout pages kept free of customers' custom code and third-party tags, with user content on separate domains; an A/B-testing visitor identifier that needs consent in the EU (the card also carries the UK statistics exception of 5 February 2026, which the output cites correctly); private guest pages kept out of the CDN; buying a commerce platform behind a translation layer, with Evans's warning on integration cost; in-app purchase, in-app account deletion and a private login for the mobile apps; and accepting a race on a registry's last requested unit and apologising with credit, never losing or double-counting an order. No false claims.

**Against the pilot.** The sessions opened 80 to 102 cards each, against 42 in the inline pilot (E-057), and added 7 to 25 points against 5. The pilot's lower count came at least partly from opening fewer cards to save context, so it understated what the cards add.

**Refused commands: none.** With each lookup asked for as one plain `python3` command, the seven sessions had 0 refusals, against 28 in 24 brain answers in E-051 and 88 in E-047. E-049 is closed with that line added to all four SKILL.md files.

**Limits.** Counts are self-reported; only the changes, at two companies, were checked. One session per company; no plain session to compare with, so this says what the cards did, not that the designs are better than they would have been without them.

**Addendum (same day).** The user raised the cap to $16.50 and the last two sessions ran: co9 (40 brainstormed, 26 sharpened, 8 confirmed, 2 changed, 4 no card, 16 added, 82 cards opened, $1.59) and co10 (40, 32, 4, 2, 2, 28 added, 114 cards opened, $2.48, finished normally two cents under its per-session cap). Both had 0 refused commands. Over all nine sessions: 2 to 4 changes each, 7 to 28 additions (median 0.40 per brainstormed point). The run's total is $16.63: the cap is checked before each session starts, so the last one took it $0.13 past $16.50. All ten companies now have a system definition (co2 from the inline pilot).

# E-059 results · round trip through the three brains, one-company pilot (T-036)

_2026-12-05. Design: [design-e059.md](design-e059.md), frozen in 0e79e9f. Inline, no billed calls: $0. All six steps' outputs stay local (`runs/roundtrip/<company>/`)._

Starting from co9's forward system definition (E-058: 16 modules, 40 brainstormed points plus 16 added from cards), the case went forward through the coding brain (F2) and the company brain (F3), then back through coding (B1, B2) to a stage-sized system design (B3), each step handing the next a note of at most 300 words in its terms.

**What each pass did.**
- **F2 coding** split the work in two: the money path (attribution, ledger, payments) written test-first with property tests, everything else simpler; it named the bought CRM "easy, not simple" and kept attribution evidence out of it, and gave rough effort and risk per capability.
- **F3 company** (9 cards) found that the unproven parts are not software: whether contractors accept and pay a revenue share, and whether ads pay back per trade and metro. It proposed a hand-run test with five contractors, dropped 9 capabilities for now (site builder, coaching, direct mail, reviews, quoting, financing, the AI platform, provisioning and ad-API automation), moved 3 to buying (CRM and inbox, AI receptionist, e-signature), and said the funded ad spend needs a raise or a credit facility.
- **B3 system design** built 4 modules instead of 16 (intake, attribution, ledger and exposure, payments). Of the 56 forward points: 34 kept, 2 bought, 4 done by hand, 16 deferred, each with its card's "skip when" line or a named company reason.

**Predictions.**
1. Holds: 9 company cards consulted (bar 5), 9 capabilities dropped and 3 bought (bar 1).
2. Narrowly fails on its first half: 11 of the 40 brainstormed points are out of the first release (deferred or done by hand), 27.5% against a bar of 30%. Over all 56 forward points the share is 36%, and 33% if bought points count, but neither was the frozen measure. The second half holds: the forward change inside the slice was kept (a touch is its own term, not the CRM's lead), and the one outside it (receptionist fallbacks) moved to the choice of vendor, with the reason written down.

By the frozen rule the workflow does not ship into crafter automatically: one condition holds, one misses by a single point, and neither branch's condition for not shipping (under 10% deferred, or no company effect) is met.

**What the counts do not show.** The largest effect was not in the deferral share but in the first release's shape: 16 modules to 4, and most of the cards' own additions (9 of 16) deferred, against 11 of 40 brainstormed points. Where the forward pass was maximal, it was mostly the added points.

**Two skip-when lines refused the deferral.** Certificate automation and accessibility say "never skip for a public product"; they are deferred only because the features that need them (tenant domains, the site builder) are out of the first release, and return in full when those do.

**Gaps log (candidates for new cards).** Stripe Connect platform liability and fees; US telemarketing and recording-consent law; businesses that fund their customers' costs; revenue leakage when customers close deals off the platform.

**Limits.** One company; the author wrote every step and every classification, so this is not blind, and the effort figures in F2 are the author's estimates.

# E-060 · first run: no usable output

_2026-12-05. $6.78 spent of about $5 approved; nothing to judge._

All four generation sessions stopped at their budget caps before writing their answer (`error_max_budget_usd`, empty result): round trips at $2.55 and $2.52 (cap $2.50), plain cuts at $0.88 and $0.83 (cap $0.80). Judging never started because generation had already passed the $6 stop, which is checked before each call.

**Why.** (1) The plain sessions drafted the design, then tried to save it to a file to count words against the 1,500-word limit; with no tools allowed this was refused, and they drafted again (24,000 to 27,000 output tokens). (2) The round-trip sessions made 31 to 37 tool turns, re-reading a growing context about 2.4 million times in cache, and ran out before the final design. (3) The caps were set from earlier sessions that did less work, and an answer arrives only at the end, so a session that hits its cap returns nothing. (4) The prompts did not say to answer in text without files.

# E-060 results · round trip vs a plain first-release cut, judged blind (rerun)

_2026-12-05. Rerun with the fixes recorded in design-e060.md before any new call; $4.16 (first, failed run $6.78; E-060 total $10.94). Companies co9 and co5. All four sessions finished with the markers (final designs of 1,583 to 1,846 words; both arms ran past the 1,500-word limit)._

| Company | Judge | Order | Round trip | Plain cut | Picked |
|---|---|---|---|---|---|
| co5 | Opus 5.5 | R first | 8 | 6 | R |
| co5 | Opus 5.5 | P first | 8 | 7 | R |
| co5 | Sonnet 5.5 | R first | 8 | 6 | R |
| co5 | Sonnet 5.5 | P first | 8 | 7 | R |
| co9 | Opus 5.5 | R first | 8 | 7 | R |
| co9 | Opus 5.5 | P first | 9 | 8 | R |
| co9 | Sonnet 5.5 | R first | 8 | 8 | R |
| co9 | Sonnet 5.5 | P first | 8.5 | 8 | R |

**First branch.** Round trip minus plain cut: +1.06 out of 10 over 8 judgments, and the round trip picked in 8 of 8 (bars +0.5 and 6 of 8), in both orders. By company: co5 +1.5, co9 +0.6. The judges' reasons for co5: the round-trip design "aims its first work at the biggest unknown: will one vertical pay for this?", with founders hand-building the first sites and charging from day one; for co9 both designs built the same evidence chain and the round trip was preferred narrowly. Length does not explain it: co5's round-trip design was the shorter of the two.

The round trip ships as a workflow in crafter/SKILL.md.

**Limits.** Two companies, one sample per arm, Claude judges. The round trip cost about three times as much per design ($1.38 to $1.41 against $0.43 to $0.49). The judging criteria include "builds first what is most uncertain", which is the company brain's own advice; a plain session given the same criteria might close part of the gap, and that control was not run. Two Sonnet replies nested their pick inside the scores object; the parser was fixed to read only X and Y scores, and the picks agree with the scores.

# E-061 results · control: a plain session told the judges' criteria

_2026-12-05. Design: [design-e061.md](design-e061.md), frozen before any call. $1.54. Both plain designs finished normally with the markers (1,764 and 1,584 words)._

| Company | Judge | Order | Round trip | Plain, told the criteria | Picked |
|---|---|---|---|---|---|
| co5 | Opus 5.5 | R first | 8 | 6 | R |
| co5 | Opus 5.5 | C first | 8 | 7 | R |
| co5 | Sonnet 5.5 | R first | 8 | 7 | R |
| co5 | Sonnet 5.5 | C first | 8 | 7 | R |
| co9 | Opus 5.5 | R first | 8 | 7 | R |
| co9 | Opus 5.5 | C first | 8 | 7 | R |
| co9 | Sonnet 5.5 | R first | 8 | 8 | R |
| co9 | Sonnet 5.5 | C first | 8 | 7 | R |

**First branch.** Round trip minus the criteria-told plain cut: +1.00 over 8 judgments, round trip picked 8 of 8 in both orders (E-060 without the criteria: +1.06). Stating the criteria barely moved the plain arm. For co5 the judges again named the round trip's first move, founders hand-running the generator for the first paying sites in one vertical to test whether anyone pays, which the plain design lacked; for co9 both designs built the same core and the round trip was preferred narrowly. crafter's round-trip section stands, with this control added.

**Limits.** Two companies, one sample per arm, Claude judges; the round-trip designs are the same two from E-060.

# E-062 · round trip for the eight remaining companies

_2026-12-05. `rt_all.py`, E-060's round-trip prompt unchanged; $10.85 (stop $14). Outputs local (`runs/roundtrip-all/`; all ten first releases together in `runs/first-releases/ALL.md`)._

All eight sessions finished normally ($1.21 to $1.51 each, 11 to 16 turns), each with the forward and backward handoffs (F2, F3, B1, B2, B3) and a final design between the markers (1,618 to 1,883 words; the 1,500-word limit was exceeded by every session, as in E-060). Four commands were refused across two sessions: one tried to filter card output with awk and grep, one tried to read its own saved tool output; neither affected the answer. All ten companies now have a first-release design. No quality claim beyond E-060 and E-061: these eight were not judged.
