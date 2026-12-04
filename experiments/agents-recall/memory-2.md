# R-180 · MCP security (OWASP cheat sheet; MCP spec security best practices), from memory

Written 2026-12-05 by Claude from memory, before reading any source.

MC1 Token passthrough is forbidden by the MCP spec: an MCP server MUST NOT accept tokens that were not explicitly issued for it (audience validation), and must not pass the client's token through to downstream APIs.
MC2 Confused deputy: an MCP proxy server using a static client ID with a third-party authorization server must obtain user consent for each dynamically registered client before forwarding to the third-party authorization flow.
MC3 Session hijacking: servers must not use sessions for authentication; session IDs must be non-deterministic/secure random, and should be bound to user-specific information.
MC4 Tool poisoning: malicious instructions hidden in tool descriptions or metadata that the model reads; "rug pull": a server changes a tool's description after approval; mitigations: review and pin tool definitions (hash), alert on changes.
MC5 Least privilege: scope tokens narrowly per server/tool; run local MCP servers sandboxed (containers) with minimal filesystem/network access; prefer stdio for local servers; don't expose local servers on all interfaces.
MC6 Human in the loop: require user confirmation for sensitive or destructive tool calls; show the full tool call arguments.
MC7 Supply chain: only install MCP servers from trusted sources; verify signatures/pin versions; beware typosquatted servers.
MC8 Server-side request forgery in OAuth metadata discovery and local server compromise (DNS rebinding for HTTP servers bound to localhost; validate Origin header).
