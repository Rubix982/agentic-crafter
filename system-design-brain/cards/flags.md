# Feature flags: kinds, lifetimes and removal

Sources, fetched 2026-12-04, cited as whole documents:
- flags-hodgson: Pete Hodgson, "Feature Toggles (aka Feature Flags)", martinfowler.com (9 October 2017).
- flags-wiki-knight: Wikipedia, "Knight Capital Group", section on the 1 August 2012 trading disruption, which cites the SEC's 2013 order. The SEC's own copy (Release No. 34-70694) refused automated requests, so its details are not quoted here.

Keeping parts that change at different rates apart is in sre.separate-change-rates; rollback in bl-rollback-safety; running old and new code side by side in ddia.compatibility-both-ways.

### flags.kinds-and-removal
- phase: operate
- ask: For each feature flag, what kind is it (unfinished work, an experiment, an operational kill switch, a permission), how long should it live, who removes it and when, and which combinations of flags are tested before a release?
- drives: A flag inventory with an owner, a creation date and an expiry for every short-lived flag; a removal task created with the flag; one place where flag decisions are made (a toggle router) rather than conditionals scattered through the code; the flag combinations run in CI; never reusing an old flag's name or meaning.
- branches:
  - if the flag hides unfinished work (a release toggle) -> it is transitional and should generally not stay much longer than a week or two (flags-hodgson).
  - if it splits users into cohorts to compare behaviour (an experiment toggle) -> the router must send each user down the same path consistently, and the flag goes once the result is in (flags-hodgson).
  - if it lets operators switch off a feature with unclear performance effects (an ops toggle) -> most are short-lived too; only a few kill switches stay for good (flags-hodgson).
  - if flags pile up -> treat them as inventory with a carrying cost: add a removal task when a flag is created, put expiry dates on them, add "time bombs" that fail a test once a flag outlives its date, or cap how many flags may exist at once (flags-hodgson).
  - if you are deciding what to test -> not every combination: test the configuration you expect to go live, the fallback with the new flags off, and, to catch future surprises, all flags on; this works only if "off" always means the old behaviour (flags-hodgson).
  - if code checks flags everywhere -> separate the decision points from the decision logic and pass the decision in, so a flag can be removed in one place (flags-hodgson).
  - if a new feature would reuse an old flag -> [inferred from the Knight case] give it a new name and delete the old code path first; a server still running the old code will read the flag with its old meaning.
- skip when: [inferred] A single developer shipping small changes straight to production with fast rollback; a branch that merges within a day needs no flag.
- story: Knight Capital, 1 August 2012: new code reused a flag that had once switched on an old function called Power Peg; a technician missed one of eight servers, which still had the Power Peg code, and orders carrying the reused flag started it. In about 45 minutes it produced some 4 million executions in 154 stocks, and Knight took a pre-tax loss of $440 million (flags-wiki-knight). Hodgson cites it as the cautionary tale for unmanaged flags, putting the loss at $460 million (flags-hodgson).
- source: Hodgson, "Feature Toggles (aka Feature Flags)", martinfowler.com, section "Managing the carrying cost of Feature Toggles" [doc flags-hodgson]
- evidence: "Savvy teams view their Feature Toggles as inventory which comes with a carrying cost"
