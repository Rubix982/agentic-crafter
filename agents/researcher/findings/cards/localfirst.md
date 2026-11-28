# Local-first and offline sync cards (web source)

Source, fetched 2026-11-27, saved in the skill's sources/ folder:
- doc local-first: Kleppmann, Wiggins, van Hardenberg & McGranaghan, "Local-First Software: You Own Your Data, in spite of the Cloud", Onward! 2019, pp. 154–178. https://martin.kleppmann.com/papers/local-first.pdf (printed page = pdf page + 153). Its evidence is three in-house prototypes used by a five-person team and about ten outside testers, without a formal evaluation (p. 171); statements about tool maturity are as of 2019.

### localfirst.primary-copy
- phase: data
- ask: On the user's device, is the data the primary copy that the app works from, with sync in the background, or a cache of the server's data that every action has to wait on?
- drives: Whether the app keeps a local database (SQLite or similar) and syncs in the background; whether it keeps working when the network or the server is down; which sync infrastructure it is built on.
- branches:
  - if every user action is a request to the server (a thin client) -> it is slow, and fragile when the connection is unstable; the authors call offline support an afterthought in most web apps, and browser local storage can be wiped when a user clears cookies, so it is no place for data that matters (p. 165).
  - if the app keeps its data locally and syncs in the background (a thick client) -> it is fast, works offline, and generally keeps working even if the server is shut down (p. 166).
  - if the app builds on a backend-as-a-service that syncs for you (Firebase, CloudKit, Realm in 2019) -> multi-device and offline come cheaply, at the cost of depending on the vendor's service lasting (p. 166).
  - if the server is not the source of truth -> it still has jobs: storing a copy for devices that are not online at the same time, backup, bridging to other servers' APIs, heavy computation (p. 173).
- skip when: [inferred] Users always work at a desk on a reliable connection, and nothing they do must continue while offline.
- story: Parse, a popular backend-as-a-service, was bought and then shut down by Facebook in 2017, and every app built on it had to move to another backend (p. 166, footnote 10).
- source: Kleppmann et al., "Local-First Software" (Onward! 2019), section "3.2 Developer Infrastructure for Building Apps", p. 166 (also pp. 165, 173) [doc local-first]
- evidence: "These thick-client apps have the advantage of being fast and working offline, because the server sync happens in the background."

### localfirst.who-writes-the-merge
- phase: data
- ask: When the same data can be changed on several devices or by several people while out of contact, who writes the code that merges their changes: the app team by hand, or an established sync technique (CRDTs, operational transformation, a sync service)?
- drives: Whether merge logic is custom code or a library; which kinds of concurrent change merge automatically; what is left as a true conflict for the app or the user.
- branches:
  - if the app team writes its own diffing, merging and conflict resolution -> the authors have seen many teams do this, and the results were often unreliable and brittle; mobile developers are usually experts in apps, not distributed systems (p. 166).
  - if using CRDTs -> concurrent changes to different objects merge automatically, as do concurrent additions to a list; only concurrent updates to the same property of the same object remain a conflict, and the CRDT keeps both values for the app or user to resolve (p. 168).
  - if the need is real-time collaborative editing -> operational transformation (as in ShareDB) was the more established technique in 2019 (p. 175).
  - if the database offers multi-master replication but leaves conflicts to application code (CouchDB, PouchDB) -> that code is hard to get right; the authors cite scaling problems with one database per user and an unfamiliar query model as further reasons for low adoption (pp. 166–168).
  - if different app versions edit the same data -> with no central server there is no authoritative current schema; the authors list safe interoperation across versions as an open problem (p. 173; see ddia.compatibility-both-ways).
- skip when: [inferred] Each record is only ever edited on one device at a time, so there is nothing to merge.
- source: Kleppmann et al., "Local-First Software" (Onward! 2019), section "3.2.2 Mobile App with Local Storage (Thick Client)", p. 166 (also pp. 168, 173, 175) [doc local-first]
- evidence: "We have seen multiple app development teams writing their own ad-hoc diffing, merging, and conflict resolution algorithms"

### localfirst.conflict-investment
- phase: data
- ask: How much should be invested in resolving conflicts between offline edits: custom merge rules and conflict screens for each kind of data, or generic merging with sensible defaults?
- drives: The size of the conflict-handling work; whether users get a conflict screen or a history view; how changes are tracked (whole records or individual fields).
- branches:
  - if changes are tracked field by field with the meaning of each data type -> in the authors' prototypes, conflicts were rare and the generic default policies were enough; they found no case needing custom merge rules (p. 172).
  - why conflicts were rare -> fine-grained tracking means two people editing different fields do not conflict, and people coordinate socially, for example by agreeing who edits which section (p. 172).
  - if a true conflict happens (the same property changed concurrently) -> the authors found either outcome often acceptable, as with two people moving the same image on a canvas (p. 172).
  - in every case -> give users a way to see how a document reached its current state; the authors' time-travel view let users step back through merged history (p. 172).
- skip when: [inferred] Data where a wrong merge has real cost (money, safety records); there the evidence here is too thin, and explicit review is safer.
- story: In their Kanban prototype, one user commented on a card while another moved it to a different column, and the merged result kept both changes (p. 172).
- source: Kleppmann et al., "Local-First Software" (Onward! 2019), section "4.2.4 Findings", p. 172 (the evidence base is described on p. 171) [doc local-first]
- evidence: "Conflicts are not as significant a problem as we feared."

### localfirst.history-growth
- phase: data
- ask: If every change is kept so that late-arriving edits can still be merged, what bounds the size of that history when a device may reconnect after months away?
- drives: Storage and memory per document on each device; whether history can be compacted; the longest a device may stay offline and still merge.
- branches:
  - if all history is kept, down to single keystrokes -> performance, memory and disk use quickly became a problem when the team used its prototype for real documents (pp. 172–173).
  - if you try to truncate history -> it is hard, because you cannot know when someone will reconnect after six months and need to merge from that point (p. 173).
  - [inferred] if a limit is acceptable -> set a maximum offline period after which a device discards its local changes or starts again from a fresh copy, and say so to users. See releaseit.what-piles-up.
- skip when: [inferred] Sync keeps only current state per record and accepts losing some concurrent edits.
- source: Kleppmann et al., "Local-First Software" (Onward! 2019), section "4.2.4 Findings", p. 172 (also p. 173) [doc local-first]
- evidence: "CRDTs accumulate a large change history, which creates performance problems."

### localfirst.offline-by-default
- phase: working
- ask: Does the app trust its local copy by default and get tested with the network switched off, or does it wait on the server and get tested only on good connections?
- drives: Caching and prefetching; what the user sees while offline; how offline behaviour is tested; export formats for the user's data.
- branches:
  - if the app waits for the network to show something the user already had -> cache aggressively and download ahead, and trust the local cache instead of making the user wait (p. 174).
  - if offline behaviour is never tested -> test with Wi-Fi off and with network shapers (Chrome DevTools network conditions, the iOS Network Link Conditioner), and watch for components that quietly need the network, such as embedded web frames (pp. 174–175).
  - if users must be able to keep their data -> export to flat, standard formats such as JSON or PDF, by mass export or continuous backup (p. 175).
- skip when: [inferred] A product that is never used away from a reliable connection.
- story: The paper's figure of the Dropbox mobile app: users spend much of their time looking at spinners, in contrast to the desktop product (p. 165).
- source: Kleppmann et al., "Local-First Software" (Onward! 2019), section "4.3.3 For Practitioners", p. 174 (also pp. 165, 175) [doc local-first]
- evidence: "Trust the local cache by default instead of making the user wait for a network fetch."

### localfirst.revoking-device-copies
- phase: security
- ask: Once data has been copied to a person's device for offline use, what happens to that copy when they leave, are unassigned, or lose the device?
- drives: How much data is synced to each device; encryption on the device; whether a remote wipe or expiry exists; what "removing access" can honestly promise.
- branches:
  - if access control is only enforced by a server -> it does not reach data already copied to a device; anyone holding a copy can change it locally, and the authors ask what "stop sharing" can mean when documents cannot be removed from others' computers (p. 174).
  - [inferred] if this matters -> sync only what each person needs (their assigned work), encrypt the local store, give copies an expiry or a remote wipe through device management, and treat revocation as stopping future sync, not erasing the past.
- skip when: [inferred] Nothing sensitive is stored on devices, or devices are company-managed and can be wiped.
- source: Kleppmann et al., "Local-First Software" (Onward! 2019), section "4.3.2 For Human-Computer Interaction (HCI) Researchers", p. 174 [doc local-first]
- evidence: "If we can't remove documents from others' computers, what does it mean to “stop sharing” with someone?"
