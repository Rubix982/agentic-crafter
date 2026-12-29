# Memory brain, batch 3: agent memory

Sources, fetched 2026-12-29 with plain curl, saved in the skill's sources/ folder (not shipped), cited as whole documents; quotes checked by `agents/researcher/findings/cite-audit/memory_audit.py`, results in `verified.tsv`:
- lost-middle: Liu et al., "Lost in the Middle: How Language Models Use Long Contexts" (TACL 2024), https://arxiv.org/abs/2307.03172
- context-rot: Hong, Troynikov, Huber (Chroma), "Context Rot: How Increasing Input Tokens Impacts LLM Performance" (July 2025), https://www.trychroma.com/research/context-rot
- coala: Sumers, Yao, Narasimhan, Griffiths, "Cognitive Architectures for Language Agents" (TMLR 2024), https://arxiv.org/abs/2309.02427
- memgpt: Packer et al., "MemGPT: Towards LLMs as Operating Systems" (2023), https://arxiv.org/abs/2310.08560
- generative-agents: Park et al., "Generative Agents: Interactive Simulacra of Human Behavior" (UIST 2023), https://arxiv.org/abs/2304.03442
- mem0: Chhikara et al., "Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory" (2025), https://arxiv.org/abs/2504.19413
- longmemeval: Wu et al., "LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory" (ICLR 2025), https://arxiv.org/abs/2410.10813
- locomo: Maharana et al., "Evaluating Very Long-Term Conversational Memory of LLM Agents" (ACL 2024), https://arxiv.org/abs/2402.17753
- reflexion: Shinn et al., "Reflexion: Language Agents with Verbal Reinforcement Learning" (NeurIPS 2023), https://arxiv.org/abs/2303.11366
- voyager: Wang et al., "Voyager: An Open-Ended Embodied Agent with Large Language Models" (2023), https://arxiv.org/abs/2305.16291
- anthropic-context-eng: Anthropic, "Effective context engineering for AI agents" (2025), https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
- anthropic-multiagent: Anthropic, "How we built our multi-agent research system" (2025), https://www.anthropic.com/research/multi-agent-research-system
- claude-memory-tool: Claude Platform docs, "Memory tool", https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- claude-context-editing: Claude Platform docs, "Context editing", https://platform.claude.com/docs/en/build-with-claude/context-editing
- claude-code-memory: Claude Code docs, "How Claude remembers your project", https://code.claude.com/docs/en/memory

Recall before reading: experiments/memory-recall/agent.md (A1–A16). Points marked [inferred] are the card author's. Related cards in the system-design brain: awsai.memory-contamination (false facts in shared memory), awsai.chunk-and-embed, applied.retrieval-baseline, llm.retrieval-permissions, llm.tool-permissions (text an agent reads can steer it), azai.chat-state-and-recovery (where history lives), gpu.prompt-caching.

### agentmem.context-is-a-budget
- ask: How much should go into the model's context at each step, and where in it, given that models use long contexts unevenly and get worse as irrelevant material piles up?
- drives: How many documents or memories to retrieve; where to put the task and the key facts; whether to rely on a long context window or keep the context small.
- branches:
  - in every case -> treat context as a finite budget with diminishing returns, and aim for the smallest set of high-signal tokens that does the job; larger windows will not remove the problem (anthropic-context-eng).
  - where to put what matters -> models use information at the very beginning or end of the context best and in the middle worst; with 20 documents and the answer in the middle, GPT-3.5's accuracy fell below its 56.1% with no documents at all (lost-middle).
  - how much to retrieve -> accuracy saturates long before retrieval recall does: 50 retrieved documents instead of 20 added about 1.5% for GPT-3.5 and 1% for Claude 1.3 (lost-middle). Retrieve fewer and better.
  - length alone -> across 18 models, performance fell as input grew even on deliberately simple tasks, faster when the question and the answer share fewer words and when near-miss distractors are present; on LongMemEval, the full ~113K-token history scored consistently below a focused ~300-token input with the same answer (context-rot).
  - how it is presented -> what matters is not only whether the information is in context but how it is laid out; surprisingly, needles were found more easily in shuffled text than in coherent essays (context-rot).
  - judging a model's long context -> needle-in-a-haystack scores test near-literal matching and overstate how well a model uses long inputs (context-rot).
- skip when: [inferred] Short, single-turn calls where everything fits comfortably.
- story: Liu et al.'s finding that adding the right document in the wrong place made GPT-3.5 answer worse than giving it nothing, and that extended-context versions of models did no better than their shorter siblings (lost-middle).
- source: Liu et al., "Lost in the Middle" [lost-middle]; Chroma, "Context Rot" [context-rot]; Anthropic, "Effective context engineering" [anthropic-context-eng]
- evidence:
  - "Context, therefore, must be treated as a finite resource with diminishing marginal returns." [anthropic-context-eng]
  - "good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome" [anthropic-context-eng]
  - "the closed-book setting; 56.1%" [lost-middle]
  - "we find that model performance saturates long before retriever recall saturates" [lost-middle]
  - "We demonstrate that even under these minimal conditions, model performance degrades as input length increases, often in surprising and non-uniform ways." [context-rot]
  - "Whether relevant information is present in a model’s context is not all that matters; what matters more is how that information is presented." [context-rot]

### agentmem.kinds-of-memory
- ask: Which kinds of memory does this agent need (working memory for the task in hand, episodic memory of past events, semantic memory of facts about the world and the user, procedural memory of skills, prompts and code), where does each live, and who may write to it?
- drives: The stores to build; which writes the agent may make on its own and which need review; what is loaded at the start of every session.
- branches:
  - working memory -> more than the prompt: a structure that persists across model calls, from which each call's prompt is assembled and into which each reply is parsed (coala).
  - episodic memory -> records of earlier decision cycles (past events, trajectories, attempts), retrieved during planning; writing new experiences is a form of learning (coala).
  - semantic memory -> facts about the world and the agent itself; retrieval-augmented generation is a read-only semantic memory, and agents may also write what they learn into it (coala).
  - procedural memory -> implicit in the model's weights and explicit in the agent's code and prompts; the agent can learn by writing to it, but that is significantly riskier than writing episodic or semantic memory, because it can introduce bugs or let the agent subvert its designers' intentions (coala). [inferred] Put procedural writes behind review.
  - when to write -> treat committing information to long-term memory as a decision the agent makes, rather than a fixed schedule (coala).
  - a working example -> Claude Code keeps two kinds: CLAUDE.md files that people write (instructions, loaded in order from organisation to user to project) and auto memory, notes Claude writes itself, with a MEMORY.md index of which the first 200 lines or 25 KB load in every session (claude-code-memory).
- skip when: [inferred] A stateless tool call or single-session assistant; the context is the only memory needed.
- story: CoALA borrows the division from cognitive architectures such as Soar, where procedural memory holds the rules, semantic memory the facts and episodic memory the experiences, and maps existing language agents onto it (coala).
- source: Sumers et al., "Cognitive Architectures for Language Agents" [coala]; Claude Code docs, "How Claude remembers your project" [claude-code-memory]
- evidence:
  - "Episodic memory stores experience from earlier decision cycles." [coala]
  - "Semantic memory stores an agent’s knowledge about the world and itself." [coala]
  - "Language agents contain two forms of procedural memory: implicit knowledge stored in the LLM weights, and explicit knowledge written in the agent’s code." [coala]
  - "it is significantly riskier than writing to episodic or semantic memory, as it can easily introduce bugs or allow an agent to subvert its designers’ intentions." [coala]
  - "the agent deliberately chooses to commit information to long-term memory" [coala]
  - "Auto memory: notes Claude writes itself based on your corrections and preferences" [claude-code-memory]

### agentmem.page-in-and-out
- ask: When the history and knowledge an agent needs exceed its context window, what stays in context, what moves to outside storage, who moves it (the model or the code), and what warns the model before something is pushed out?
- drives: The layout of the prompt (fixed instructions, an editable working block, recent messages); the outside stores; memory warnings; the file handler behind a memory tool and its safeguards.
- branches:
  - MemGPT's layout -> the context holds read-only system instructions, a fixed-size working context the model edits only through function calls, and a first-in-first-out queue of messages headed by a running summary of what was evicted; outside it sit recall storage (every message) and archival storage (documents and notes) (memgpt).
  - before eviction -> at a warning threshold (MemGPT uses 70% of the window) the model is told memory is under pressure so it can save what matters; at 100% the oldest messages (for example half the window) are evicted and the running summary updated; evicted messages stay readable through function calls (memgpt).
  - load on demand -> keep lightweight references (file paths, stored queries, links) in context and load the data through tools when it is needed (anthropic-context-eng).
  - Claude's memory tool -> a /memories directory that Claude checks before starting a task and writes as it works; your application runs every file operation, so it must reject any path outside /memories (canonicalise and check every path), strip sensitive data, cap file sizes and delete files not accessed for a long time (claude-memory-tool).
  - with compaction -> compaction keeps the active context small, and memory keeps what must survive the summary (claude-memory-tool).
- skip when: [inferred] Sessions that never approach the window, with nothing that must carry over between sessions.
- story: MemGPT's analogy: an operating system gives programs the illusion of more memory than RAM by paging to disk; MemGPT gives the model the illusion of a longer context by paging between the prompt and outside stores (memgpt).
- source: Packer et al., "MemGPT" [memgpt]; Claude docs, "Memory tool" [claude-memory-tool]
- evidence:
  - "The first index in the FIFO queue stores a system message containing a recursive summary of messages that have been evicted from the queue." [memgpt]
  - "e.g. 70% of the context window" [memgpt]
  - "they are stored indefinitely in recall storage and readable via MemGPT function calls." [memgpt]
  - "agents built with the “just in time” approach maintain lightweight identifiers (file paths, stored queries, web links, etc.) and use these references to dynamically load data into context at runtime using tools" [anthropic-context-eng]
  - "The memory tool operates client-side: Claude requests file operations, and your application runs them." [claude-memory-tool]
  - "Your implementation must validate every path in every command to prevent directory traversal attacks." [claude-memory-tool]
  - "Periodically delete memory files that haven’t been accessed in a long time." [claude-memory-tool]

### agentmem.what-to-retrieve
- ask: When the agent recalls from a long memory, how are memories ranked (by similarity alone, or also by how recent and how important they are), at what granularity are they stored, and when does the agent write higher-level summaries of what it has seen?
- drives: The retrieval score; the unit of storage (session, exchange, fact); keys and timestamps on memories; when to write reflections.
- branches:
  - ranking -> Generative Agents scores each memory on recency (exponential decay, 0.995 per game hour since it was last retrieved), importance (the model rates each memory 1 to 10 when it is stored) and relevance (cosine similarity of embeddings), each min-max normalised and weighted equally; the top memories that fit go into the prompt (generative-agents).
  - higher-level memory -> when the importance of recent events sums past a threshold (150), the agent writes reflections, about two or three times a day, and these are retrieved like other memories; ablations show observation, planning and reflection each matter (generative-agents).
  - granularity -> store each exchange (a round), not whole sessions; compressing everything into extracted facts loses information overall but helps questions that span sessions (longmemeval).
  - keys -> index memories by their text plus extracted facts about the user: 9.4% better recall and 5.4% better answers (longmemeval).
  - time -> time-agnostic memory does poorly on questions about when things happened; attach timestamps to facts and narrow queries by time, improving recall on temporal questions by 6.8-11.3% (longmemeval).
  - reading -> even with perfect recall, answers from retrieved memories can be wrong; how they are presented to the model matters (longmemeval).
- skip when: [inferred] Small memories that fit in the context whole.
- story: Generative Agents seeded one agent with the wish to throw a Valentine's Day party; the town's agents then spread invitations, asked each other out and turned up together, from memories retrieved this way (generative-agents).
- source: Park et al., "Generative Agents" [generative-agents]; Wu et al., "LongMemEval" [longmemeval]
- evidence:
  - "Our decay factor is 0.995." [generative-agents]
  - "In our implementation, all 𝛼s are set to 1." [generative-agents]
  - "we generate reflections when the sum of the importance scores for the latest events perceived by the agents exceeds a threshold (150 in our implementation)" [generative-agents]
  - "Instead of sessions, round is the more optimal granularity for storing and utilizing the interactive history." [longmemeval]
  - "Naive time-agnostic memory designs perform poorly on temporal reasoning questions." [longmemeval]
  - "Even with perfect memory recall, accurately utilizing retrieved items is non-trivial." [longmemeval]

### agentmem.write-update-forget
- ask: When the agent learns something new about a user or the world, does it add a memory, update one, delete one the new fact contradicts, or do nothing, and what removes memories that are stale, contradictory or never used?
- drives: The write path for memories; conflict handling; expiry; whether to keep the whole history in context instead.
- branches:
  - extraction -> after each exchange, extract candidate facts using a running summary of the conversation and the latest messages (mem0).
  - update -> for each candidate, retrieve the most similar stored memories and let the model choose ADD (new), UPDATE (complementary), DELETE (contradicted) or NOOP, through a tool call (mem0).
  - against keeping everything in context -> Mem0 cut p95 latency from about 17 seconds to 1.44 and saved over 90% of tokens, but the full-context approach kept a slight accuracy edge; memory is a cost trade, not a free gain (mem0).
  - changed facts -> knowledge updates are their own ability to test, separate from recall (longmemeval; agentmem.test-the-memory).
  - forgetting -> delete memory files not accessed for a long time (claude-memory-tool).
  - instructions that contradict -> if two memory instructions conflict, the model may follow either; review memory files and remove outdated or conflicting ones (claude-code-memory).
  - whose text it is -> [inferred] a memory inherits the trust of its source; facts or instructions taken from web pages, emails or documents can be planted (see llm.tool-permissions and awsai.memory-contamination in the system-design brain).
- skip when: [inferred] Append-only logs that are never read back as facts.
- story: Mem0's motivating case: a user says they are vegetarian, then talks about programming for hours, then asks for dinner ideas; a full-context approach must find the one dietary fact buried in thousands of tokens of code discussion (mem0).
- source: Chhikara et al., "Mem0" [mem0]
- evidence:
  - "DELETE for removal of memories contradicted by new information" [mem0]
  - "Although the full-context approach can provide a slight accuracy edge, the memory-based systems offer a more practical trade-off" [mem0]
  - "Mem0 attains a 91% lower p95 latency and saves more than 90% token cost" [mem0]
  - "If two instructions contradict each other, Claude may pick one arbitrarily." [claude-code-memory]

### agentmem.compact-notes-or-subagents
- ask: For a task that runs longer than one context window, will the agent compact the conversation, keep structured notes outside the context, hand parts to sub-agents with clean contexts, or clear old tool results, and what is lost each way?
- drives: Compaction prompts and triggers; a notes file or to-do list; sub-agent hand-offs and where their output goes; tool-result clearing and its effect on the prompt cache.
- branches:
  - compaction -> summarise the conversation near the limit and restart from the summary; too aggressive a summary drops details whose importance only shows later, so tune the compaction prompt on real agent traces, first for recall, then for precision (anthropic-context-eng).
  - clearing tool results -> the lightest form of compaction: raw results deep in the history are rarely needed again (anthropic-context-eng); the API's tool-result clearing invalidates the cached prompt prefix each time, so clear enough tokens at once (clear_at_least) to make it worth it (claude-context-editing).
  - structured notes -> the agent writes progress to a file outside the context (a to-do list, a NOTES.md) and reads it back after a reset (anthropic-context-eng).
  - sub-agents -> each explores with its own clean context, possibly tens of thousands of tokens, and returns a 1,000-2,000-token summary (anthropic-context-eng); the lead saves its plan to memory because context beyond 200,000 tokens is truncated, and sub-agents can write outputs to files and pass references instead of copying them through the lead; multi-agent runs use about 15 times the tokens of chat (anthropic-multiagent).
  - choosing -> compaction for long back-and-forth, notes for iterative work with milestones, sub-agents for research that explores in parallel (anthropic-context-eng).
  - what survives -> in Claude Code, project-root CLAUDE.md is re-read from disk after /compact, while instructions given only in conversation can be lost; put lasting instructions in the file (claude-code-memory).
- skip when: [inferred] Tasks that finish well within one context window.
- story: Claude playing Pokémon kept tallies in its own notes across thousands of game steps ("for the last 1,234 steps I've been training my Pokémon in Route 1"), and after each context reset read them back and carried on (anthropic-context-eng).
- source: Anthropic, "Effective context engineering" [anthropic-context-eng]; Anthropic, "How we built our multi-agent research system" [anthropic-multiagent]; Claude docs, "Context editing" [claude-context-editing]
- evidence:
  - "overly aggressive compaction can result in the loss of subtle but critical context whose importance only becomes apparent later" [anthropic-context-eng]
  - "One of the safest lightest touch forms of compaction is tool result clearing" [anthropic-context-eng]
  - "Tool result clearing: Invalidates cached prompt prefixes when content is cleared." [claude-context-editing]
  - "returns only a condensed, distilled summary of its work (often 1,000-2,000 tokens)" [anthropic-context-eng]
  - "since if the context window exceeds 200,000 tokens it will be truncated and it is important to retain the plan" [anthropic-multiagent]
  - "multi-agent systems use about 15× more tokens than chats" [anthropic-multiagent]
  - "Project-root CLAUDE.md survives compaction: after /compact, Claude re-reads it from disk and re-injects it into the session." [claude-code-memory]

### agentmem.learn-from-attempts
- ask: Does the agent keep anything from its own attempts (reflections on what went wrong, working code it can reuse), and what stops it storing a wrong lesson or a broken skill and reusing it?
- drives: Whether to keep a reflection buffer or a skill library; the check a lesson or skill must pass before it is stored; how many lessons fit in context.
- branches:
  - reflections -> after a failed attempt, the agent writes a short verbal reflection into an episodic buffer and reads it on the next try; Reflexion reached 91% pass@1 on HumanEval against GPT-4's 80%; the buffer was capped at one to three reflections to fit the context (reflexion).
  - wrong lessons -> self-written tests can all pass on a wrong solution, a false positive the agent then learns from; false negatives are the safer error (reflexion).
  - skills -> Voyager stores programs that solved a task in a skill library indexed by an embedding of their description, only after the task is confirmed complete, and composes them for new tasks: 3.3x more unique items and key milestones up to 15.3x faster than prior methods; without the library, progress plateaus (voyager).
  - in every case -> storing skills is writing to procedural memory, the riskiest kind (agentmem.kinds-of-memory); store only what passed a check.
- skip when: [inferred] One-shot tasks that do not recur.
- story: Voyager, placed in a new Minecraft world, reused its stored skill library to solve new tasks from scratch, where other methods struggled to generalise (voyager).
- source: Shinn et al., "Reflexion" [reflexion]; Wang et al., "Voyager" [voyager]
- evidence:
  - "91% pass@1 accuracy on the HumanEval coding benchmark, surpassing the previous state-of-the-art GPT-4 that achieves 80%." [reflexion]
  - "by a maximum number of stored experiences, Ω (usually set to 1-3) to adhere to max context LLM limitations." [reflexion]
  - "it is possible that all tests pass on an incorrect solution and lead to a false positive label" [reflexion]
  - "Each program is indexed by the embedding of its description" [voyager]
  - "VOYAGER w/o skill library exhibits a tendency to plateau in the later stages." [voyager]

### agentmem.test-the-memory
- ask: How will you know the agent's memory works: which abilities are tested (pulling out a fact, combining sessions, reasoning about time, following a changed fact, saying it does not know), over how long a history, and against which baselines?
- drives: The memory test set; history lengths; baselines (full context, plain retrieval); which failures to look for.
- branches:
  - abilities -> test five separately: information extraction, multi-session reasoning, temporal reasoning, knowledge updates and abstention; LongMemEval's 500 questions sit in histories of about 115K tokens (or 1.5M), and commercial assistants and long-context models lost about 30% accuracy over sustained interactions (longmemeval).
  - length and speakers -> LoCoMo's conversations average 300 turns and 9K tokens over up to 35 sessions; models trailed humans by 56%, by 73% on temporal questions, and long-context models did 83% worse on adversarial questions, often attributing things to the wrong speaker (locomo).
  - baselines -> compare with full context (slightly more accurate, far costlier) and with plain retrieval (mem0); [inferred] use your own transcripts, since benchmark gains may not transfer.
  - early on -> start with small samples; early changes have large effects that a few test cases will show (anthropic-multiagent).
- skip when: [inferred] No memory beyond the current session.
- story: In LoCoMo, long-context models often misassigned dialogue or events to the wrong speaker, a failure plain accuracy on easy questions would not reveal (locomo).
- source: Wu et al., "LongMemEval" [longmemeval]; Maharana et al., "LoCoMo" [locomo]
- evidence:
  - "evaluate five core long-term memory abilities of chat assistants: information extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention." [longmemeval]
  - "with commercial chat assistants and long-context LLMs showing a 30% accuracy drop on memorizing information across sustained interactions." [longmemeval]
  - "each encompassing 300 turns and 9K tokens on avg., over up to 35 sessions." [locomo]
  - "They are especially prone to misassigning dialogs or events to the wrong speaker." [locomo]
  - "A prompt tweak might boost success rates from 30% to 80%." [anthropic-multiagent]
