It isn't a simple app. Most of what you see is an ordinary web app: login, a chat box, a list of past chats. The hard part is that every reply runs on a GPU for seconds, the reply is written out a word at a time, and GPUs are scarce and expensive. Most of the design follows from that. Here it is in five parts, each marked as either publicly known or my inference.

**1. The ordinary part.** Login, settings and the chat list are normal web servers behind load balancers. No single server matters, so you add more as traffic grows. This is the "scale from zero to millions" pattern in *System Design Interview* (Xu, ch. 1).

**2. The expensive part: GPU time is the bottleneck.**
- You can add web servers in minutes. GPU capacity is bought months ahead, so when demand jumps, the only choices are to limit it or refuse it.
- **Limits per plan.** Free users get message caps and paid users get more. That's rate limiting by customer tier.
- **Refusing quickly beats answering slowly.** In early 2023 ChatGPT showed an "at capacity, come back later" page. That's the rule from *Release It!*: "generating a slow response is worse than refusing a connection or returning an error" (Nygard, p. 100). Slow answers make people press reload, and reloads add even more traffic.
- **Launch spikes.** When image generation launched in March 2025, Altman said the GPUs were "melting", and OpenAI added temporary limits. Nygard: "Any special offer meant for a group of 10,000 users is guaranteed to attract millions" (p. 88).
- **Routing.** ChatGPT's GPT-5 uses a router that decides whether a question goes to a fast model or a slower reasoning model. Huyen: "route simpler queries to cheaper models" (genai platform, "Router").

**3. Streaming.** The reply appears word by word, so each answer holds a connection open for seconds to minutes. With millions of people chatting, the servers holding those connections become their own part to design (Xu, ch. 12, pdf p. 182).

**4. Chat history is publicly known, and simpler than you'd expect.**
- OpenAI wrote in January 2026 that ChatGPT's main database is a single PostgreSQL primary, which takes every write, with about 50 read-only copies across regions. It isn't sharded.
- That works because chat history is read far more than it's written. It's the textbook shape: "one primary database takes every write and several read-only copies serve reads" (Xu, pdf p. 12). The book's example is Stack Overflow, which served 10 million monthly visitors from one master database (pdf p. 28).
- The same card names the limit: read copies "add no write capacity." Microsoft's write-up of OpenAI's setup says writes were the problem still left.

**5. How it broke is also public.**
- On 11 December 2024, ChatGPT, the API and Sora were down for about four hours.
- A new monitoring service overloaded the cluster's control system (the Kubernetes API). Normal services depended on that same system for DNS, the lookup that finds other machines' addresses.
- Services with cached DNS entries kept working for a while, then failed.
- Amazon's static-stability rule says to keep doing what you were doing, "on the last information received," when a control system fails (Builders' Library, "Static stability"). *Building Secure and Reliable Systems* says the same about hidden dependencies like DNS (Adkins et al., ch. 8, p. 171).

**What the cards don't cover:** how one GPU serves many users at once (batching requests together, reusing work for shared text such as a system prompt). That is model-serving engineering, and none of the books or sources reach it. I also don't know OpenAI's GPU counts or how its routing works internally.

On the blind test: I wrote these points myself, so this doesn't count, and the test card stays open. If you jot down 10 to 15 lines of your own about ChatGPT, even rough ones like "how do they stop free users eating all the GPUs?", that would be the blind test. Or say so and I'll close it.

Sources:
- [OpenAI, "Scaling PostgreSQL to power 800 million ChatGPT users"](https://openai.com/index/scaling-postgresql/)
- [Microsoft, "OpenAI and PostgreSQL scaling with Microsoft Azure"](https://www.microsoft.com/en-us/startups/blog/openai-and-postgresql-scaling-with-microsoft-azure/)
- [OpenAI status page, Dec 2024 incident write-up](https://status.openai.com/incidents/ctrsv3lwd797/write-up)
- [TechCrunch on the telemetry-service outage](https://techcrunch.com/2024/12/13/openai-blames-its-massive-chatgpt-outage-on-a-new-telemetry-service)
- [Render, "A hidden DNS dependency in Kubernetes"](https://render.com/blog/a-hidden-dns-dependency-in-kubernetes)