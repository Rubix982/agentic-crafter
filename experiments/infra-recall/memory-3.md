# R-054 · Cloud account security and NGINX, from memory

Written 2026-12-04 by Claude from memory, before opening the books.

Dotson, Practical Cloud Security (2019)
- PC1 Shared responsibility: the provider secures the cloud, you secure what you put in it.
- PC2 Protect the root or owner account: strong password, hardware or app MFA, do not use it for daily work; separate accounts for administration.
- PC3 Least privilege for identities; prefer roles and temporary credentials; review permissions regularly.
- PC4 Know your assets and data: inventory, classify data, encrypt at rest and in transit.
- PC5 Separate environments (production, development) into different accounts or projects.

Aivaliotis or the Apress NGINX book; Corona, NGINX: A Practical Guide (2015 preview)
- NG1 limit_req_zone with a shared memory zone and rate; burst and nodelay control queueing of excess requests.
- NG2 proxy_cache with proxy_cache_valid; stale content on errors (proxy_cache_use_stale).
- NG3 location matching order: exact, prefix with ^~, regular expressions in order, longest prefix.
- NG4 worker_processes auto; worker_connections.
