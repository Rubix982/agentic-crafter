# R-111 · GraphQL security (OWASP GraphQL Cheat Sheet), from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP GraphQL Cheat Sheet
- GQ1 Disable introspection (and GraphiQL / playground) in production, or restrict it to authorised users, so attackers cannot read the whole schema.
- GQ2 Limit query depth, so deeply nested or circular queries (author -> posts -> author ...) cannot exhaust the server.
- GQ3 Limit or analyse query cost/complexity (and the amount of data returned, e.g. pagination limits on lists), rather than only counting requests.
- GQ4 Limit batching and aliases: many operations in one request (array batching, or the same field repeated under aliases) bypass request-count rate limits and enable brute force, e.g. many login attempts in one HTTP request.
- GQ5 Add timeouts on query execution (server, and per resolver) so slow queries are cut off.
- GQ6 Authorisation must be checked in every resolver / at the field and object level (including on edges and nodes), not only at the endpoint; IDOR through node/ID lookups.
- GQ7 Validate all input with strict types, allow-lists, and treat arguments passed into SQL/NoSQL/OS commands as untrusted (injection still applies); use custom scalars for validated formats.
- GQ8 Do not return verbose errors or stack traces in production (and field suggestions "Did you mean ..." can leak the schema even with introspection off).
- GQ9 Persisted queries / allow-listed operations for first-party clients reduce the attack surface.
- GQ10 CSRF: do not accept mutations over GET, and be careful with content types that browsers can send cross-site.
