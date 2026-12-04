# R-149 · Boundaries (Clean Code ch. 8), from memory

Written 2026-12-05 by Claude from memory, before reading the chapter. (Chapter written by James Grenning in Clean Code.)

Robert C. Martin (ed.), Clean Code (2008), ch. 8 "Boundaries"
- BD1 There is a natural tension between the provider of an interface (who wants broad applicability) and the user (who wants it focused on their needs).
- BD2 Example: java.util.Map passed around the system gives every caller far more power (clear, put anything) than needed; wrap it in a class (e.g. Sensors) that exposes only what the application needs, so changes to the Map interface affect one place.
- BD3 Do not pass third-party types like Map around the system or return them from public APIs; keep them inside the class that uses them.
- BD4 Learning tests: write tests that exercise the third-party API the way you intend to use it, to learn it and to detect behaviour changes when a new version arrives; "learning tests are better than free" (Jim Newkirk); example with log4j.
- BD5 Using code that does not yet exist: define the interface you wish you had (the "Transmitter" example), and write an adapter once the real API is known.
- BD6 Clean boundaries: code at the boundaries needs clear separation and tests that define expectations; depend on something you control rather than something you don't, or it will end up controlling you.
