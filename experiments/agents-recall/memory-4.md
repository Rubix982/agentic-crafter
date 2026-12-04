# R-183 · OWASP RAG Security Cheat Sheet, from memory

Written 2026-12-05 by Claude from memory, before reading it. I have not seen this
sheet; these are guesses.

RG1 Enforce access control at retrieval time: filter by the requesting user's permissions (metadata filters, per-tenant indexes/namespaces), not after generation.
RG2 Data poisoning at ingestion: validate and sanitise documents before indexing; track provenance; restrict who can add content.
RG3 Indirect prompt injection via retrieved documents: treat retrieved text as untrusted data, separate it from instructions.
RG4 Embedding inversion / leakage: embeddings can reveal source text; protect vector stores like the source data (encryption, access control).
RG5 Multi-tenant isolation in vector databases; avoid shared indexes without tenant filters.
RG6 Keep permissions in sync when source documents change or are deleted; re-index and remove stale chunks.
RG7 Logging and monitoring of retrieval queries; rate limiting to prevent bulk extraction.
