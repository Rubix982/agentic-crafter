# R-097 · Pass dependencies in or reach for them, from memory

Written 2026-12-04 by Claude from memory, before reading the sources.

Clean Code, ch. 11 "Systems"
- DI1 Separate constructing a system from using it: the startup process (building objects and wiring them) is a separate concern from the runtime logic.
- DI2 Lazy initialisation inside a getter (if (service == null) service = new MyServiceImpl()) hard-codes a dependency on the concrete class and makes testing harder.
- DI3 Move construction to main (or factories), so the rest of the system assumes objects are already built; Dependency Injection is an application of Inversion of Control, where an object does not resolve its own dependencies but receives them through constructors or setters.

Growing Object-Oriented Software, Guided by Tests (Freeman & Pryce)
- DI4 Objects should receive the collaborators they depend on, typically through the constructor, rather than reaching for global state or creating them; GOOS calls this context independence.
- DI5 GOOS distinguishes dependencies (required, passed in the constructor), notifications (listeners) and adjustments (policy objects with defaults).

Working Effectively with Legacy Code (Feathers)
- DI6 Singletons are global variables in disguise and make classes hard to test; techniques such as Introduce Static Setter or Parameterize Constructor break the dependency so a test can substitute it.
