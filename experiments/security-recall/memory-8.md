# R-104 · Session lifetime, from memory

Written 2026-12-04 by Claude from memory, before re-reading the saved sheet (its session-ID entropy section was read this morning for R-044, so this test may be partly contaminated).

OWASP Session Management Cheat Sheet
- SE1 Renew the session ID after any privilege level change, above all at login, to prevent session fixation.
- SE2 Idle timeout: 2–5 minutes for high-value applications, 15–30 minutes for low-risk ones.
- SE3 Absolute timeout: a maximum session lifetime regardless of activity, typically 4–8 hours depending on how the application is used.
- SE4 Timeouts must be enforced on the server, not only by client-side JavaScript.
- SE5 Logout must invalidate the session on the server, not only delete the cookie; offer a visible logout button.
