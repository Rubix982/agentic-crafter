# R-052 · What Kurose & Ross say about application-level networking, from memory

Written 2026-12-04 by Claude from memory, before opening the book (Computer Networking: A Top-Down Approach, 7th ed., 2017).

- KR1 Non-persistent HTTP costs two round-trip times per object plus transmission time: one RTT for the TCP handshake, one for the request and response.
- KR2 Persistent connections (HTTP/1.1 default) reuse the TCP connection; pipelining reduces further.
- KR3 DNS servers cache records for the TTL; caching reduces load and latency; stale records persist until the TTL expires.
- KR4 DNS is hierarchical: root, TLD, authoritative; local DNS server does iterative queries; root servers' count (13 named, many instances).
- KR5 CDNs place content near users: "enter deep" (Akamai) versus "bring home" (Limelight); DNS redirects clients to a CDN server.
- KR6 TCP slow start and congestion control: throughput limited early in a connection; short transfers never reach full speed.
- KR7 Queueing delay grows sharply as traffic intensity La/R approaches 1; never design a system with traffic intensity above 1.
