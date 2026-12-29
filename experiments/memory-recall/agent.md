# R-196 · Agent memory, from memory

Written 2026-12-29 by Claude from memory, before fetching or reading any source. Scored against the sources after the cards are written.

A1 Liu et al., "Lost in the Middle" (2023): on multi-document question answering and key-value retrieval, accuracy is highest when the relevant information is at the beginning or end of the context and lowest in the middle (a U shape), even for long-context models; with 20 documents, GPT-3.5's accuracy with the answer in the middle fell below its accuracy with no documents at all.
A2 Chroma, "Context Rot" (2025): across 18 models, performance falls as input length grows even on simple tasks, and distractors and low similarity between the question and the needle make it worse; needle-in-a-haystack scores overstate long-context ability.
A3 Anthropic, "Effective context engineering for AI agents" (2025): context is a finite resource with diminishing returns (an "attention budget"); the goal is the smallest set of high-signal tokens; long-horizon techniques are compaction, structured note-taking and sub-agent architectures; agents can retrieve just in time through tools (file paths, queries) instead of loading everything up front.
A4 CoALA (Sumers et al. 2023) divides agent memory into working memory (the current context) and long-term memories: episodic (past experiences), semantic (facts about the world and the user) and procedural (skills and code, plus the model's weights and prompts); actions are internal (reasoning, retrieval, learning) or external (grounding).
A5 MemGPT (Packer et al. 2023) treats the context window as an operating system treats RAM: a main context (system instructions, working context, a FIFO message queue) and external context (recall storage of the full history, archival storage for documents); the model moves data with function calls, and a memory-pressure warning at about 70% of the window prompts it to save what matters before messages are evicted at 100% with a recursive summary.
A6 Generative Agents (Park et al. 2023): each agent keeps a memory stream of observations; retrieval scores each memory by recency (exponential decay, 0.995 per hour), importance (rated 1-10 by the model) and relevance (embedding cosine similarity), summed with equal weights after min-max normalisation; reflections are written when the summed importance of recent events passes a threshold (150); ablations show memory, reflection and planning each add to believability.
A7 Mem0 (Chhikara et al. 2025): an extraction phase pulls candidate facts from the latest exchange (using a conversation summary and recent messages), and an update phase compares each with similar stored memories and picks ADD, UPDATE, DELETE or NOOP through a model tool call; on LoCoMo it reports higher accuracy than full context with about 90% fewer tokens and 91% lower p95 latency; a graph variant stores relations between entities.
A8 LongMemEval (Wu et al. 2024): 500 questions testing five long-term memory abilities (information extraction, multi-session reasoning, temporal reasoning, knowledge updates, abstention); commercial chat assistants and long-context models lose about 30% accuracy over sustained interactions; it recommends splitting sessions, fact-augmented keys and time-aware queries.
A9 LoCoMo (Maharana et al. 2024): very long multi-session conversations (about 300 turns and 9K tokens on average, up to 35 sessions); models lag humans, especially on temporal and adversarial questions; long-context models and retrieval help only partly.
A10 Reflexion (Shinn et al. 2023): after a failed attempt the agent writes a verbal self-reflection into an episodic memory buffer and reads it on the next attempt; it reached 91% pass@1 on HumanEval against GPT-4's 80%.
A11 Voyager (Wang et al. 2023): a Minecraft agent stores working programs in a skill library indexed by embeddings of their descriptions, retrieves them for new tasks and composes them; it found about 3.3x more unique items than baselines and unlocked the tech tree faster.
A12 Anthropic's memory tool (2025) is a client-side file directory (/memories) that Claude can view, create, edit and delete, with storage controlled by the application; it pairs with context editing, which clears old tool results once the context passes a threshold.
A13 Anthropic's multi-agent research system (2025): the lead agent saves its plan to memory because context beyond 200K tokens is truncated; subagents work in their own context windows and return condensed results; multi-agent runs used about 15x the tokens of chat.
A14 Memory an agent writes can be poisoned: text from a web page or email can plant instructions or false facts that persist across sessions, so memory writes need the same distrust as tool inputs.
A15 Embedding similarity alone retrieves topically similar but outdated or contradicted facts; memories need timestamps, and newer facts must be able to supersede older ones.
A16 Claude Code's memory is CLAUDE.md files loaded at the start of a session in a hierarchy (enterprise, project, user), and the conversation is compacted automatically near the context limit.

## Scored 2026-12-29, after the cards were written

| Claim | Result | Against |
|---|---|---|
| A1 Lost in the Middle | supported (closed-book 56.1%); missed that 50 retrieved documents beat 20 by only about 1.5% | lost-middle |
| A2 Context Rot | supported; missed that shuffled haystacks were easier than coherent ones | context-rot |
| A3 Anthropic context engineering | supported | anthropic-context-eng |
| A4 CoALA's memory types | supported; missed that writing procedural memory is "significantly riskier" | coala |
| A5 MemGPT | supported (70% warning, flush at 100%, evicted messages kept in recall storage) | memgpt |
| A6 Generative Agents scoring | supported (recency decays per game hour since last retrieval, not since creation) | generative-agents |
| A7 Mem0 | partly, with an error: the two phases, the four operations, 90% tokens and 91% p95 latency are supported, but Mem0 did not beat full context on accuracy; the paper says full context keeps a slight edge (the 26% gain is over OpenAI's memory) | mem0 |
| A8 LongMemEval | supported | longmemeval |
| A9 LoCoMo | supported (lag behind humans by 56%, 73% on temporal; 83% worse on adversarial) | locomo |
| A10 Reflexion | supported; missed the 1-3 reflection cap and the false-positive risk of self-written tests | reflexion |
| A11 Voyager | supported (3.3x items, up to 15.3x faster milestones) | voyager |
| A12 Claude memory tool | supported; missed the path-traversal, size and expiry safeguards | claude-memory-tool |
| A13 multi-agent research system | supported (200,000 tokens, 15x chat) | anthropic-multiagent |
| A14 memory poisoning | not checkable in these sources (covered by the system-design card awsai.memory-contamination) | — |
| A15 timestamps and superseding facts | supported | longmemeval, mem0 |
| A16 Claude Code memory | partly: CLAUDE.md load order supported; missed auto memory (MEMORY.md, first 200 lines or 25 KB); automatic compaction near the limit not stated on this page | claude-code-memory |

Totals: 13 supported, 2 partly (one containing an error), 1 not checkable.
