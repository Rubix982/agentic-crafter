# R-103 · Mass assignment, from memory

Written 2026-12-04 by Claude from memory, before fetching the sources.

OWASP Mass Assignment Cheat Sheet
- MA1 Frameworks bind request parameters to object fields automatically; an attacker adds fields the form did not show (isAdmin, role, balance) and the framework sets them. Also called autobinding or object injection; the GitHub 2012 incident (a Rails mass-assignment flaw let a user add an SSH key to another organisation's repository) is the classic case.
- MA2 Defences: allow-list the bindable fields, or block-list the sensitive ones (allow-listing preferred); use data transfer objects (DTOs) that expose only editable fields.

OWASP API Security Top 10 2023, API3 Broken Object Property Level Authorization
- MA3 API3:2023 merges two 2019 items, excessive data exposure (returning more properties than the client should see) and mass assignment (accepting properties the client should not set).
- MA4 Prevention: return only the properties the user may read, avoid generic serialisation such as to_json() of the whole object, and validate which properties the user may change; keep response schemas minimal.
