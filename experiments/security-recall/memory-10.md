# R-106 · Error responses that leak internals, from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP Error Handling Cheat Sheet
- EH1 Unhandled errors can reveal stack traces, framework and library versions, file paths, SQL queries and other internals that help an attacker.
- EH2 Use a global error handler that returns a generic message (with a reference ID the user can quote to support) and logs the details on the server.
- EH3 Disable debug or development error pages in production configuration.
- EH4 Return an appropriate HTTP status code (4xx for client errors, 5xx for server errors) and, for APIs, a standard error body such as RFC 7807 problem details.
