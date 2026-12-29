# Yes, several. The context window isn't the real constraint.

A 1M-token window means you *can* send everything. Cost, latency, answer quality, and compliance are reasons you usually shouldn't.

## 1. Cost grows with every message

You pay for the full history on every turn, not once per conversation. Suppose a long-tenured customer has 300K tokens of history and input costs a few dollars per million tokens. That's roughly $1 per message before the model writes anything, and a 20-turn chat repeats it 20 times. Prompt caching helps within a session. But caches expire after minutes to an hour, so each new conversation months later pays full price again. Your best customers, who have the longest histories, become your most expensive to serve.

## 2. Latency

Processing a several-hundred-thousand-token prompt adds seconds before the first token appears. Support users notice. You'll also hit tokens-per-minute rate limits much sooner, which caps how many customers you can serve at once.

## 3. Answer quality often gets worse, not better

- **Stale facts compete with current ones.** The customer's old address, cancelled plan, and resolved bug from March all sit next to today's reality. The model may act on outdated information or reopen settled issues.
- **Retrieval inside long contexts is imperfect.** Models handle long inputs far better than they used to. Still, finding the one relevant commitment ("we promised a refund in October") in 500K tokens of chatter is less reliable than putting that fact in front of the model directly.
- **Noise dilutes instructions.** Your system prompt and policies become a tiny fraction of the input.

## 4. You still need an overflow strategy

Some customers will exceed 1M tokens eventually, especially with tool outputs, logs, or pasted attachments. You need summarization or retrieval anyway, so design for it now.

## 5. Security and compliance

- **Prompt injection persists.** Anything a user, or a pasted email, ever wrote is replayed into every future request forever.
- **Privacy work gets harder.** Deletion requests, retention limits, and data minimization under GDPR/CCPA mean editing raw transcripts and resending personal data on every call.
- **Mistakes get amplified.** A wrong statement the assistant once made becomes "history" it may repeat.

## What I'd build instead: tiered memory

1. **Authoritative facts from your systems of record.** Pull account, plan, orders, and open tickets from your CRM and billing at request time. Don't infer them from old chats.
2. **A curated memory profile.** At the end of each conversation, extract durable facts: preferences, commitments made, unresolved issues. Each fact gets a timestamp and a link to its source conversation. Facts can be updated, superseded, or deleted. Keep it to a few thousand tokens.
3. **Per-conversation summaries.** A short record of what happened and how each case was resolved.
4. **Retrieval as a tool.** Let the model search past transcripts when it needs detail ("what exactly did we tell them about the warranty?"). Don't preload everything.
5. **The current conversation, verbatim.**
6. **A stable prompt prefix for caching.** Put the system prompt and memory profile first so they cache well.

## Measure it

Build an evaluation set from real long-history customers, with questions like:

- Does the assistant remember the open commitment?
- Does it avoid acting on the stale address?

Compare full-history against tiered memory on accuracy, cost, and latency. In my experience, tiered memory wins or ties on accuracy and wins clearly on cost and latency.

Use the large window as headroom for long single sessions and big retrieved documents, not as your memory system.