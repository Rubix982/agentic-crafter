# Networking for application builders (Kurose & Ross)

Source, from the user's library:
- kurose: James F. Kurose & Keith W. Ross, *Computer Networking: A Top-Down Approach*, 7th ed. (2017). The PDF has no printed page numbers; cited by PDF page.

Load-balancer health checks are in ha.health-checks; queueing at busy people in phoenix.queue-at-busy-people, which is the same arithmetic as kurose.traffic-intensity.

### kurose.round-trips
- phase: scale-and-stakes
- ask: How many network round trips does a user's request cost before the first byte arrives (connection set-up, each request and response, each extra call the page or app makes), and how long is one round trip for your farthest users?
- drives: Reusing connections; how many separate requests a page or client makes; where servers sit relative to users; batching chatty API calls.
- branches:
  - if each object or call opens a new connection -> each costs about two round trips (one to set up the TCP connection, one for the request and response) plus transmission time (kurose pdf p. 134).
  - if connections are kept open (HTTP/1.1 persistent connections and later) -> later requests to the same server skip the set-up round trip; new connections also cost server memory for buffers and state (kurose pdf p. 134).
  - if users are far from the servers -> every round trip grows with distance, so the count of round trips matters more than the size of small responses. [inferred]
  - if a client makes many small sequential calls -> [inferred] each one pays at least a round trip; batch them or serve them in one response.
- skip when: [inferred] Internal batch jobs where latency does not matter.
- story: The book's back-of-the-envelope figure: requesting one HTML file over a new connection costs two round trips plus the file's transmission time (kurose pdf p. 134).
- source: Kurose & Ross, "Computer Networking: A Top-Down Approach", pdf p. 134 (7th ed., section on HTTP non-persistent and persistent connections)
- evidence: "the total response time is two RTTs plus the transmission time at the server of the HTML file"

### kurose.dns-caching
- phase: operate
- ask: When you change where a hostname points (moving hosts, switching providers, failing over), how long will resolvers around the world keep the old answer?
- drives: Time-to-live on records you may change; lowering it well before a planned move; keeping the old address serving during the overlap; whether failover relies on DNS at all.
- branches:
  - if a record changes -> DNS servers that cached the old mapping keep answering with it until they discard it, which the book says is often set to two days (kurose pdf p. 168).
  - if a migration is planned -> [inferred] lower the record's TTL ahead of time by at least the old TTL, so caches expire quickly when you switch, then raise it again.
  - if failover depends on a DNS change -> [inferred] users behind caches keep reaching the failed address until their cache expires; keep the old endpoint answering, or fail over behind a stable address.
- skip when: [inferred] Hostnames that never change.
- story: The book's example: a second NYU host asking for cnn.com a few hours after the first gets the answer straight from the local DNS server's cache (kurose pdf p. 168).
- source: Kurose & Ross, "Computer Networking: A Top-Down Approach", pdf p. 168 (7th ed., section "DNS Caching"; also p. 167)
- evidence: "DNS servers discard cached information after a period of time"

### kurose.traffic-intensity
- phase: scale-and-stakes
- ask: For each queue in the system (a link, a worker pool, a database, a person), is the average arrival rate safely below what it can process, and how bursty are the arrivals?
- drives: Utilisation targets well below 100%; capacity planning for bursts; where queues form and how long they may grow.
- branches:
  - if work arrives faster on average than it can be processed (traffic intensity above 1) -> the queue grows without bound; the "golden rule" is to design so traffic intensity is no greater than 1 (kurose pdf p. 67).
  - if intensity is close to 1 -> average queueing delay rises steeply; a small rise in load gives a much larger rise in delay (kurose pdf p. 67).
  - if arrivals come in bursts -> queues form even when the average is below capacity (kurose pdf p. 67).
- skip when: [inferred] Systems far below capacity with smooth arrivals.
- story: Kurose's highway analogy: on a road that is usually congested, a small increase in traffic makes the delay far worse (kurose pdf p. 67).
- source: Kurose & Ross, "Computer Networking: A Top-Down Approach", pdf p. 67 (7th ed., section on queuing delay)
- evidence: "Design your system so that the traffic intensity is no greater than 1."
