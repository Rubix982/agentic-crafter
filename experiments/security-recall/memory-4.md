# R-100 · CORS, from memory

Written 2026-12-04 by Claude from memory, before fetching the sources.

MDN, Cross-Origin Resource Sharing (CORS)
- CO1 Browsers block scripts from reading cross-origin responses unless the server allows the origin with Access-Control-Allow-Origin; CORS relaxes the same-origin policy, it does not add protection to the server.
- CO2 "Simple" requests are sent without a preflight; other requests (non-simple methods or headers, such as JSON content type) trigger a preflight OPTIONS request.
- CO3 For credentialed requests (cookies), the server must send Access-Control-Allow-Credentials: true and a specific origin; the wildcard * is not allowed with credentials.
- CO4 Vary: Origin should be sent when the allowed origin depends on the request, so caches do not serve one origin's response to another.

OWASP HTML5 Security Cheat Sheet, CORS section
- CO5 Do not use Access-Control-Allow-Origin: * for anything that is not completely public; validate the Origin against an allow list rather than reflecting it; CORS is not an access-control mechanism, so still check authorisation on the server.
