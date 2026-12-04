# R-182 · OWASP AI Agent Security Cheat Sheet, from memory

Written 2026-12-05 by Claude from memory, before reading it. I have not seen this
sheet; these are guesses.

AG1 Least privilege per tool and per agent; scoped, short-lived credentials; no shared admin tokens.
AG2 Human approval for high-risk actions, showing exactly what will happen; approvals tied to the specific action and parameters and not reusable for other actions.
AG3 Treat all external content (web pages, emails, documents, tool output) as untrusted input that can carry prompt injection.
AG4 Memory poisoning: validate and isolate what goes into long-term memory; per-user memory separation; expiry.
AG5 Multi-agent systems: don't trust messages from other agents implicitly; authenticate agents; limit delegation depth.
AG6 Logging and monitoring of agent actions for audit; anomaly detection; kill switch / circuit breakers; rate and cost limits.
AG7 Output validation before execution; sandbox code execution.
