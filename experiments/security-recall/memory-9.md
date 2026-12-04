# R-105 · Open redirects, from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP Unvalidated Redirects and Forwards Cheat Sheet
- OR1 When an application redirects to a URL taken from a request parameter (?next=, ?returnUrl=), attackers can craft links on your trusted domain that send users to phishing sites.
- OR2 Defences: avoid redirects to user-supplied destinations; if needed, map a short ID to a server-side list of URLs, or validate against an allow-list; accept only relative paths on your own site; consider a warning page before leaving the site.
- OR3 Unvalidated forwards (server-side transfers to another handler) can bypass access-control checks.
- OR4 Validation must handle tricks such as protocol-relative URLs (//evil.example), backslashes, encoded characters and javascript: URLs.
