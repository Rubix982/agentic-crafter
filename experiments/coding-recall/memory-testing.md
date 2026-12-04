# R-044 · What testing books say, from memory

Written 2026-12-04 by Claude from memory, before opening any of them.

Martin, Clean Code (2008), ch. 9 Unit Tests
- CC1 The three laws of TDD: no production code before a failing test; no more of a test than is enough to fail; no more production code than is enough to pass.
- CC2 Keep tests clean: dirty tests are worse than none, because they become a liability as the code changes.
- CC3 One concept per test; "single assert" as a guideline (Dave Astels).
- CC4 F.I.R.S.T.: fast, independent, repeatable, self-validating, timely.
- CC5 A domain-specific testing language; build-operate-check.

Freeman & Pryce, Growing Object-Oriented Software, Guided by Tests (2009)
- GO1 Start each feature with a failing acceptance test; the outer loop (acceptance) and inner loop (unit).
- GO2 Mock roles, not objects; only mock types you own; write adapters for third-party APIs.
- GO3 Listen to the tests: test pain is design feedback.
- GO4 Tell, don't ask; interface discovery through mocks.
- GO5 Walking skeleton first.

Feathers, Working Effectively with Legacy Code (2004)
- WF1 Legacy code is code without tests.
- WF2 The legacy code dilemma: to change code safely you need tests; to put tests in place you often have to change code.
- WF3 Seams: places to alter behaviour without editing in that place (object seams, link seams, preprocessing seams).
- WF4 Characterization tests record what the code actually does.
- WF5 Sprout method/class and wrap method/class to add behaviour without touching untested code.
- WF6 Unit tests run fast: a test that talks to a database or network is not a unit test (with a rule of thumb like a tenth of a second).

Beck, Extreme Programming Explained (2nd ed., 2004)
- XP1 Test-first programming; ten-minute build; continuous integration.
- XP2 Values: communication, simplicity, feedback, courage, respect.

Claessen & Hughes, QuickCheck (ICFP 2000)
- QC1 Properties written as Haskell functions; random test data from generators; type classes (Arbitrary) choose generators.
- QC2 Testing is not proof; check the distribution of test data (classify, collect).
- QC3 Shrinking minimal counterexamples (in later versions, perhaps not the 2000 paper).

Fowler, "Mocks Aren't Stubs" (2007)
- MF1 Classical versus mockist TDD; state versus behaviour verification.
- MF2 Test doubles: dummy, fake, stub, spy, mock (Meszaros's terms).
- MF3 Mockist tests couple to implementation; classical tests can fail in many places when one thing breaks.
