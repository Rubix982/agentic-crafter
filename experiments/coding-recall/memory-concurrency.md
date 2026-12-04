# R-078 · Concurrency styles, from memory

Written 2026-12-04 by Claude from memory, before reading any source.

SICP §3.4 "Concurrency: Time Is of the Essence"
- SC1 Assignment and state make time matter; with concurrent processes the order of events is not fixed, so programs with shared state can behave differently on different runs.
- SC2 The bank-account example: two withdrawals interleaving their reads and writes of a balance lose one update.
- SC3 Serializers (mutual exclusion) restrict interleavings; multiple shared resources bring deadlock, avoided e.g. by acquiring in a fixed order.

Effective Go, "Concurrency" / "Share by communicating"
- EG1 "Do not communicate by sharing memory; instead, share memory by communicating."
- EG2 Pass ownership of data through channels so only one goroutine accesses it at a time; data races cannot occur by design.

Joe Armstrong, "Making reliable distributed systems in the presence of software errors" (PhD thesis, 2003)
- JA1 Processes share no memory and interact only by sending messages; failures are isolated in a process.
- JA2 "Let it crash": do not program defensively; let a failing process die and have another process (a supervisor) detect it and recover.
- JA3 Error recovery is handled by supervision trees, separating the code that does the work from the code that handles errors.
