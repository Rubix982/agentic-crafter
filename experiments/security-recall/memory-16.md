# R-121 · OAuth 2.0 security (RFC 9700), from memory

Written 2026-12-04 by Claude from memory, before fetching the RFC.

IETF RFC 9700, "Best Current Practice for OAuth 2.0 Security" (BCP 240, January 2025)
- OA1 Redirect URIs must be compared by exact string matching (except the port for localhost native apps); no pattern or prefix matching, which enabled open-redirect and code-theft attacks.
- OA2 Clients must use PKCE (or, for confidential clients, the OpenID Connect nonce) to prevent authorization code injection; public clients must use PKCE; authorization servers must support PKCE; use S256, not plain.
- OA3 The implicit grant (response_type=token) should not be used; use the authorization code grant with PKCE instead, so tokens are not exposed in the URL / browser history.
- OA4 The resource owner password credentials grant must not be used.
- OA5 CSRF protection on the redirect: PKCE provides it; otherwise use the state parameter with a one-time value bound to the user agent; OIDC nonce also works.
- OA6 Access tokens should be audience-restricted and sender-constrained (mTLS or DPoP) where possible; refresh tokens for public clients must be sender-constrained or rotated (refresh token rotation) to detect theft.
- OA7 Mix-up attacks: clients using several authorization servers must defend against mix-up (the iss parameter in the authorization response, RFC 9207, or distinct redirect URIs per server).
- OA8 Do not use open redirectors at the client or authorization server; the authorization server must not redirect automatically to an unverified URI on error.
- OA9 Access token privileges should be restricted to the minimum needed (scope, audience).
- OA10 Authorization codes must be single-use, short-lived; if a code is reused, the AS should revoke tokens issued with it.
