# R-133 · NGINX limit_req, from memory

Written 2026-12-05 by Claude from memory, before fetching the sources.

nginx.org, ngx_http_limit_req_module (and the NGINX blog "Rate Limiting with NGINX")
- NX1 The module uses the leaky bucket method; limit_req_zone defines a shared memory zone keyed by e.g. $binary_remote_addr with a rate such as 10r/s; a 1 MB zone holds about 16,000 states (64-byte states).
- NX2 Without burst, requests exceeding the rate are rejected immediately; burst=N lets up to N excess requests queue, and they are delayed so that the rate is respected.
- NX3 nodelay serves the burst requests immediately (no delay) while still counting them against the rate, so the burst slots free at the configured rate.
- NX4 delay=N (since 1.15.7) is two-stage limiting: the first N excess requests pass without delay, the rest of the burst are delayed.
- NX5 Rejected requests get status 503 by default; limit_req_status can change it (e.g. to 429).
- NX6 Several limit_req directives can apply at once; the most restrictive (with delay) applies.
- NX7 limit_req_dry_run (since 1.17.1) counts and logs without rejecting; limit_req_log_level sets the log level.
- NX8 Rates below one per second are written per minute (e.g. 30r/m).
- NX9 If the zone storage is exhausted, the least recently used state is removed; if that does not free space, the request is rejected with an error.
