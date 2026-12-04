# R-154 · Ruthless Testing (The Pragmatic Programmer), from memory

Written 2026-12-05 by Claude from memory, before reading the section.

Andrew Hunt & David Thomas, The Pragmatic Programmer (1999), "Ruthless Testing"
- RT1 Pragmatic programmers are driven to find their bugs now, so they don't have to endure the shame of others finding them later; tip: "Test Early. Test Often. Test Automatically."
- RT2 Tip: "Coding Ain't Done 'Til All the Tests Run."
- RT3 What to test: unit testing, integration testing, validation and verification (does it meet users' needs), resource exhaustion, errors and recovery (memory, disk, CPU, network), performance testing, usability testing.
- RT4 Use saboteurs to test your testing: deliberately introduce bugs (or have a separate person do it) to check that the tests catch them (tip: "Use Saboteurs to Test Your Testing"); this is the idea behind mutation testing.
- RT5 Test state coverage, not code coverage: line or branch coverage can be 100% while important states (combinations of data values) go untested; e.g. a function dividing by (a - b) with full coverage still fails when a equals b.
- RT6 Find bugs once: once a human tester finds a bug, it should be the last time a human finds it; add an automated test so it is checked from then on.
- RT7 Testing should be automated and part of the build; the testing project's code should be as good as production code (test code is production code).
