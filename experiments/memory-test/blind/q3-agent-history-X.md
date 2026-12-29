**Short answer:** it will work in a demo and get worse in production. There are five problems.

**1. Cost and latency grow with each customer's history.** Every turn re-sends the whole history, so your longest-standing customers become your most expensive and slowest. Prompt caching helps within one session. A customer who comes back weeks later pays the full input cost again. In Mem0's benchmark, sending the full context had a p95 latency of about 17 s. Their memory approach took 1.44 s and used over 90% fewer tokens.

**2. Accuracy falls as the history grows, even when the fact is there.** Models use the start and end of a context best and the middle worst. On LongMemEval, the full ~113K-token history scored below a focused ~300-token input that held the same answer. Commercial assistants and long-context models lost about 30% accuracy over long-running conversations. A 1M window tells you what fits, not what the model will actually use. Needle-in-a-haystack scores overstate long-context ability.

**3. Old and conflicting facts.** Months of support history include old addresses, cancelled plans, workarounds that were later fixed, and promises that were replaced. The full history gives the model every version and no rule for which one wins. These benchmarks show their biggest weaknesses on exactly this: changed facts and questions about time. LoCoMo also found long-context models mixing up who said what. In support, that means confusing what your agent promised with what the customer claimed.

**4. Privacy and security.** Every request ships all of the customer's personal data. Deletion requests mean editing transcripts. Anything pasted into a past conversation, including a planted instruction, rides along in every future prompt.

**5. The window still runs out.** Your heaviest users will eventually pass 1M tokens or your cost ceiling. You'll need to cut history somehow, and a designed cut beats a last-minute one.

**What I'd build instead**
- **Look up facts in your systems, not in memory.** Fetch account, plan, orders and open tickets from your CRM or ticketing system on each request. The model shouldn't "remember" what a database already knows.
- **Keep a small customer profile**: preferences, recurring issues and commitments made. After each conversation, pull out candidate facts. Compare each with the profile, then add it, update an entry, delete one it contradicts, or skip it. Store a timestamp and source with each fact.
- **Send recent conversations in full and make older ones searchable.** Store each exchange separately, not whole conversations. Timestamp each one, rank by relevance and recency, and allow filtering by date.
- **Order the prompt deliberately.** Instructions and profile go first, the current conversation last, and keep retrieved history small.
- **Send short histories whole.** The design matters for the customers with long histories.

**Test before you decide.** Sending the full history is a fair baseline: in Mem0's tests it was slightly *more* accurate than extracted memory, on benchmark histories much shorter than yours. Build a test set from your own transcripts covering:
- recalling a fact
- combining information from several conversations
- "when did…?" questions
- changed facts, such as a new address
- saying "I don't know"

Run full history against the memory design at your real history lengths, for a typical customer and your longest. Compare accuracy, p95 latency and cost per conversation. The figures above come from public benchmarks, not support logs, so trust your own numbers.

Sources: Liu et al., "Lost in the Middle" (2023); Chroma, "Context Rot" (2025); Wu et al., LongMemEval (2024); Maharana et al., LoCoMo (2024); Chhikara et al., Mem0 (2025); Anthropic, "Effective context engineering".