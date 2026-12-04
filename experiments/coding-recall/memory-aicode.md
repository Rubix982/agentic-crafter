# R-156 · Security of AI-generated code, from memory

Written 2026-12-05 by Claude from memory, before fetching the papers.

Pearce, Ahmad, Tan, Dolan-Gavitt, Karri, "Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions" (IEEE S&P 2022)
- AK1 The authors prompted GitHub Copilot with 89 scenarios built around MITRE's "Top 25" CWEs, producing 1,689 programs.
- AK2 About 40% of the generated programs were vulnerable.
- AK3 They studied three axes: diversity of weakness (different CWEs), diversity of prompt (small changes to the same scenario), and diversity of domain (C, Python, and Verilog hardware code).
- AK4 Copilot's output quality varied with small changes in the prompt (comments, metadata such as author names), and it reproduced insecure patterns present in its training data.

Perry, Srivastava, Kumar, Boneh, "Do Users Write More Insecure Code with AI Assistants?" (ACM CCS 2023)
- UA1 A user study with 47 participants doing security-related programming tasks (e.g. encryption/decryption, signing, path handling, SQL), with or without an AI assistant based on OpenAI's codex-davinci-002.
- UA2 Participants with the AI assistant wrote significantly less secure code on most tasks than those without.
- UA3 Participants with the assistant were more likely to believe they had written secure code (overconfidence).
- UA4 Participants who trusted the AI less and engaged more with the prompts (rephrasing, adjusting parameters like temperature) produced code with fewer vulnerabilities.
