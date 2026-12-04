# R-068 · Feature flags, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Pete Hodgson, "Feature Toggles (aka Feature Flags)" (martinfowler.com, 2017)
- FF1 Four kinds: release toggles, experiment toggles, ops toggles, permissioning toggles, placed on two axes: how long they live and how dynamic the decision is.
- FF2 Release toggles should be short-lived (days to a couple of weeks); toggles have a carrying cost, so teams should keep their number down, e.g. with expiry dates or "time bomb" tests that fail if a toggle is still present.
- FF3 Separate the decision point from the decision logic (a toggle router), and avoid scattering conditionals; inject the decision.
- FF4 Test the configurations you expect to release, the fallback configuration, and all toggles on.

SEC order on Knight Capital (October 2013)
- KC1 On 1 August 2012 Knight deployed new code to seven of its eight servers; the eighth still held old "Power Peg" code, which a repurposed flag switched on.
- KC2 In about 45 minutes Knight sent millions of orders and lost about $460 million.
- KC3 Power Peg had not been used since 2003 but was never removed.
- KC4 No second technician reviewed the deployment, and Knight had no written deployment procedures; the SEC fined it $12 million.
