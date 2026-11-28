# Google API Improvement Proposal cards (web source)

Source, fetched 2026-11-28, saved in the skill's sources/ folder: AIPs from https://github.com/aip-dev/google.aip.dev (aip/general/NNNN.md), published at https://google.aip.dev/NNN. Written for Google's resource-oriented APIs (protocol buffers and JSON over HTTP); cited by AIP number and section. AIPs carry changelogs and are revised over time; the saved copy is the cited version.

### aip.long-running-operations
- phase: integrations
- ask: For any API call that takes a long time (provisioning, imports, exports, reports), does the client wait on an open request, or get back an operation it can check later?
- drives: An operation resource with its own ID and status; how clients poll; how a resource looks while it is still being created or deleted; error reporting for work that fails later.
- branches:
  - if the work takes significant time -> return an operation token, like a future or promise, that the client uses to track progress and fetch the result, instead of blocking (AIP-151, introduction).
  - while a resource is being created or deleted by such an operation -> it should still appear in Get and List, marked as not usable through a state field (AIP-151, "Long-running operations" guidance on create and delete).
  - if several operations target one resource -> the API may queue them rather than run them at once, or reject parallel ones (AIP-151, "Parallel operations").
  - the operation's result and metadata types are part of the contract; changing them later breaks clients (AIP-151, "Backwards compatibility"). See sdi.slow-work, releaseit.answer-now-or-later.
- skip when: [inferred] Every call finishes well within an ordinary request timeout.
- source: Google AIP-151 "Long-running operations", introduction (also guidance and "Parallel operations") [doc aip-151]
- evidence: "it is often a poor user experience to simply block while the task runs"

### aip.etag-freshness
- phase: integrations
- ask: When two clients edit the same record through the API, does the server detect that the second one is working from stale data, or does the later write silently overwrite the earlier one?
- drives: An etag on resources; conditional updates and deletes; the error returned on a mismatch; whether etags are required.
- branches:
  - add an etag -> the server returns a checksum of the resource's current content; the client sends it back with the update; if it no longer matches, the server refuses with an ABORTED error instead of applying the change (AIP-154).
  - if the client sends no etag -> the server should normally allow the request, though some resources may require etags on every change (AIP-154).
  - this is optimistic concurrency at the API edge; inside the database the same race needs its own handling (ddia.lost-updates, ddia.check-then-write-race).
- skip when: [inferred] Each record has exactly one writer.
- story: The AIP's own example: two processes update the same resource in parallel, and the later one "stomps over" the work of the first (AIP-154, introduction).
- source: Google AIP-154 "Resource freshness validation", introduction (also guidance) [doc aip-154]
- evidence: "two processes updating the same resource in parallel could create a race condition"

### aip.paginate-from-start
- phase: integrations
- ask: Will every API call that returns a list be paginated from its first release, with opaque page tokens, even while the lists are still small?
- drives: Page size defaults and maximums; page token format; how far API internals leak into the contract.
- branches:
  - add pagination at the outset -> adding it later to an existing method breaks clients: if the new default page is smaller than what was returned before, older clients wrongly assume they have every item (AIP-158 guidance; AIP-180, "default behavior").
  - page size -> optional, with a documented default, coerced down to a maximum instead of failing; the API may return fewer items than asked (AIP-158).
  - page tokens -> opaque, URL-safe and not parseable by users; if users can take them apart they will, and the pagination internals become part of the API you can never change (AIP-158, "Opacity").
  - see releaseit.cap-every-list for why lists grow without bound in production.
- skip when: [inferred] Collections with a small, fixed maximum size by design.
- source: Google AIP-158 "Pagination", guidance (also "Opacity"; AIP-180) [doc aip-158]
- evidence: "RPCs returning collections of data must provide pagination at the outset"

### aip.soft-delete
- phase: data
- ask: When a user deletes something by mistake, can it be undeleted, and for how long before it is gone for good?
- drives: A deleted state with delete and purge times; an undelete operation; whether lists show deleted items; the purge schedule.
- branches:
  - if recovering from mistakes matters -> make delete a soft delete: mark the resource deleted, record delete and purge times, and offer an Undelete operation (AIP-164).
  - lists hide deleted resources unless asked (show_deleted), while a direct Get still returns them rather than NOT_FOUND (AIP-164, "List and Get").
  - purge on a reasonable schedule, such as automatically after a set period (AIP-164).
  - legal deletion duties (ddia.personal-data) and retention after cancellation (saas.tenant-lifecycle) decide how long the window can be; see bsrs.restore-from-loss for recovering from deletion by bugs or attackers.
- skip when: [inferred] Data that must be erased immediately on request, or records that are never deleted (append-only ledgers).
- source: Google AIP-164 "Soft delete", introduction (also "Undelete", "List and Get") [doc aip-164]
- evidence: "A service that supports undelete makes it possible for users to recover resources that were deleted by accident."

### aip.what-breaks-clients
- phase: integrations
- ask: Before changing a published API, has the change been checked against all three kinds of compatibility: code still compiles, messages still parse, and the behaviour is still what a reasonable developer would expect?
- drives: Change review rules for the API; which changes need a new major version; defaults for new fields.
- branches:
  - three kinds -> source compatibility (old code still compiles), wire compatibility (old code still parses messages), and semantic compatibility (old code still gets what most reasonable developers would expect, which can be a judgement call) (AIP-180).
  - allowed in the same major version -> new optional fields, new methods, new enum values in request-only enums; a new client-set field must default to the old behaviour (AIP-180).
  - not allowed -> new required fields, removing or renaming anything, changing a field's type, moving fields in or out of a oneof; add the new element instead and keep the old one (AIP-180).
  - versions -> expose only a major version, run versions side by side, and retire old ones through a communicated deprecation period (AIP-185; compare microservices.api-change-policy, which recommends a URL segment such as /v1/).
- skip when: [inferred] The API has no callers outside the team that deploys it.
- source: Google AIP-180 "Backwards compatibility", introduction (also guidance; AIP-185 "API Versioning") [doc aip-180]
- evidence: "Code written against a previous version must continue to receive what most reasonable developers would expect."
