# Flow and delivery cards (process books)

Sources, from the user's library:
- tps: Taiichi Ohno, *Toyota Production System: Beyond Large-Scale Production* (English ed., 1988). The PDF has no printed page numbers; cited by PDF page.
- phoenix: Gene Kim, Kevin Behr & George Spafford, *The Phoenix Project* (2013), a novel; cited by printed page. Claims are spoken by characters, chiefly the mentor Erik.
- aad: James Shore & chromatic, *The Art of Agile Development*, 1st ed. (2007); cited by printed page.

Delivery measures (lead time, deployment frequency, change failure, restore time) are in the accelerate.* and dora.* cards; the theory of constraints for a company's focus is in the company brain (company.what-not-to-build).

### tps.overproduction
- phase: working
- ask: Is anything being produced ahead of the need for it (features nobody has asked for, code generated faster than it can be reviewed, tested or released), and is that extra output hiding the real problems?
- drives: What starts only when something downstream pulls for it; a limit on work started but not finished; how fast generated code is allowed to outrun review and release.
- branches:
  - if more is made than the next step needs -> treat the surplus as waste, not output; Ohno calls overproduction the worst waste because it hides the others (tps pdf p. 82).
  - if busy-looking work is counted as work -> separate the work that is needed from the rest; Ohno's line could make 125 pieces a day with the same people once unnecessary work and overproduction were removed (tps pdf p. 42).
  - if the question is "why are we making too much?" -> Toyota's answer was a visible pull signal that stops production when nobody downstream needs more; kanban came from it (tps pdf p. 41).
  - if AI tools make code cheap to generate -> [inferred] the risk moves from building too slowly to building ahead of review, testing and customers; limit how much unreviewed generated code may exist at once.
- skip when: [inferred] A throwaway prototype whose only purpose is to learn.
- story: Ohno's line of ten workers making 100 pieces a day had the capacity to make 125 all along; it was being lost to unnecessary work and overproduction (tps pdf p. 42).
- source: Ohno, "Toyota Production System", pdf p. 82 (also pp. 41–42)
- evidence: "the waste of overproduction - our worst enemy - because it helps hide other wastes"

### tps.stop-and-ask-why
- phase: working
- ask: When something goes wrong (a failing test, a bad deploy, a defect a customer finds), does work stop until the cause is found and fixed, or do people patch the symptom and keep going?
- drives: Whether a red build blocks new work; who may stop the line; how root causes are recorded; whether the same fault recurs.
- branches:
  - if an abnormality appears -> stop; at Toyota the workers themselves push the stop button, and machines are built to stop on their own when something is wrong (autonomation) (tps pdf p. 31).
  - if the fix is a replacement part -> ask why five times; replacing the blown fuse or the pump shaft without finding the unlubricated bearing and the worn strainer means the problem recurs within months (tps pdf pp. 40–41).
  - if a model generated the faulty code -> [inferred] ask why the tests did not catch it, not only how to fix the line; the missing test is usually the root cause to fix.
- skip when: [inferred] Never for faults that reach users; for exploratory spikes, stopping can wait until the spike becomes real work.
- story: Ohno's machine that stopped: an overload blew the fuse; the bearing was not lubricated; the pump was not pumping enough; its shaft was worn; there was no strainer, so metal scrap got in. Fixing the fuse alone would have brought the failure back (tps pdf p. 40).
- source: Ohno, "Toyota Production System", pdf p. 31 (five whys pp. 40–41)
- evidence: "the workers themselves should push the stop button to halt production if any abnormality appears"

### phoenix.unplanned-work
- phase: working
- ask: What share of your time goes to unplanned work (outages, urgent fixes, support fires), and is technical debt growing it until nothing planned gets done?
- drives: Tracking work by type (business projects, internal projects, changes, unplanned work); time protected for paying down the debt that causes the fires; a visible board of all work in progress.
- branches:
  - if all work is counted as one stream -> split it into the four types, so the unplanned share becomes visible (phoenix p. 196).
  - if most of the week is firefighting -> there is little time or energy left to plan, so the fires continue; reserve time for the work that prevents them (phoenix p. 196).
  - if iterations have no spare capacity -> add slack so surprises do not break commitments; Shore's analogy is a power cord stretched so taut that any bump pulls the plug (aad pp. 247–248).
- skip when: [inferred] Before launch, when nothing is in production yet.
- story: Parts Unlimited's IT operations, in the novel, spend their time on outages and escalations until the mentor tells the narrator that unchecked technical debt makes unplanned work the only work (phoenix p. 196).
- source: Kim, Behr & Spafford, "The Phoenix Project", p. 196
- evidence: "Left unchecked, technical debt will ensure that the only work that gets done is unplanned work!"

### phoenix.queue-at-busy-people
- phase: working
- ask: Which person or step does every piece of work pass through, how busy are they, and how long does work wait in their queue?
- drives: Utilisation targets for the people (or the single founder) everything depends on; the number of hand-offs per task; whether scarce experts are protected from interruptions.
- branches:
  - if a person or step is almost fully busy -> expect long waits: wait time is the share of time busy divided by the share idle, so a resource 90% busy makes work wait nine times as long as one 50% busy (phoenix p. 235).
  - if a task passes through several busy hand-offs -> the waits add up; in the novel, seven hand-offs at 90% busy gave sixty-three hours of queueing for "thirty seconds of typing" (phoenix p. 235).
  - if one expert is involved in everything -> that person is the constraint; protect their time and standardise the work that flows through them (phoenix; see company.what-not-to-build for the theory of constraints).
  - if you are a solo founder -> [inferred] you are every step's queue; keeping yourself 100% busy guarantees that each new request waits longest.
- skip when: [inferred] Work that one person starts and finishes alone with no hand-offs.
- story: The novel's change that needed thirty seconds of typing but passed seven busy hand-offs, and so spent sixty-three hours waiting (phoenix p. 235).
- source: Kim, Behr & Spafford, "The Phoenix Project", p. 235 (ch. 23)
- evidence: "The wait time is the ‘percentage of time busy’ divided by the ‘percentage of time idle.’"

### aad.done-done
- phase: working
- ask: When a piece of work is called finished, is it tested, integrated, deployable, migrated and accepted, or only coded?
- drives: A written completion checklist; whether "done" includes the installer, the database migration and the customer's review; how much unfinished work piles up before a release.
- branches:
  - if "done" means coded -> partly finished work carries hidden costs that surface at release as an unpredictable amount of remaining work (aad p. 156).
  - if you want a definition -> Shore's checklist: tested, coded, designed (refactored), integrated end to end, builds, installs, migrates the schema, reviewed by customers, fixed, accepted (aad p. 156).
  - if the software cannot be deployed at the end of an iteration -> stories are not done done; the aim is that you could ship after any iteration, even if you normally wait (aad p. 156).
  - if a model says the feature is done -> [inferred] apply the same checklist; generated code is usually at the "coded" stage.
- skip when: [inferred] Spikes and experiments that will be thrown away.
- story: Liz reports a feature done in half a day; it turns out to be unintegrated, untested and missing its installer and schema changes, and the customer demo has to wait days (aad pp. 155–156).
- source: Shore & chromatic, "The Art of Agile Development", practice "Done Done", p. 156
- evidence: "Partially finished stories result in hidden costs to your project."
