# R-117 · Load-balancing algorithms and session persistence (HAProxy), from memory

Written 2026-12-04 by Claude from memory, before reading Ramirez's pages.

Nick Ramirez, Load Balancing with HAProxy (2016)
- LB1 roundrobin (the default) sends requests to servers in turn, adjusted by each server's weight; it suits short, uniform requests.
- LB2 leastconn sends each new connection to the server with the fewest active connections; it suits long-lived connections (database connections, WebSockets, LDAP) where requests vary in length.
- LB3 source hashes the client's IP address so the same client goes to the same server; it breaks when many users share one IP (NAT, proxies) and redistributes when servers are added or removed.
- LB4 uri (and url_param, hdr) hash on parts of the request, useful for caches so the same object is served by the same cache server.
- LB5 first sends connections to the first server until it reaches its maxconn, then the next, so unused servers can be turned off (cloud cost).
- LB6 Session persistence (sticky sessions) with a cookie: HAProxy inserts a cookie (cookie SERVERID insert indirect nocache) naming the server, and routes later requests with that cookie to the same server; alternatively stick tables keyed on source IP or a session cookie.
- LB7 Persistence works against even load distribution and against failover: if the server dies, the session held in its memory is lost; better to keep session state in a shared store so any server can serve any request.
- LB8 Weights let stronger servers take more traffic; a weight of 0 drains a server.
