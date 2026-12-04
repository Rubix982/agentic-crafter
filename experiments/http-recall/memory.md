# R-059 · HTTP caching, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

RFC 9111, HTTP Caching (June 2022, replaces RFC 7234)
- RC1 A shared cache (proxy, CDN) must not store a response to a request with an Authorization header unless the response explicitly allows it (public, s-maxage or must-revalidate).
- RC2 `private` means only a private (browser) cache may store the response; `no-store` means no cache may store any part of it.
- RC3 `no-cache` does not forbid storing; it requires revalidation with the origin before each reuse.
- RC4 Without explicit freshness, caches may use heuristic freshness; a typical heuristic is 10% of the time since Last-Modified.
- RC5 `s-maxage` applies only to shared caches and overrides max-age there.

MDN, HTTP caching guide
- MD1 Personalised responses need `private`; forgetting it can let a shared cache serve one user's content to others.
- MD2 Cache busting: put a version or content hash in the URL of static assets, serve them with a long max-age (a year) and `immutable`; serve the HTML that references them with `no-cache` so new versions are picked up.
- MD3 `immutable` tells the browser not to revalidate on reload while fresh.
- MD4 `Vary` makes the cache key include request headers (e.g. Accept-Encoding); varying on Cookie or User-Agent fragments the cache.
