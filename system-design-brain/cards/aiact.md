# EU AI Act: transparency duties for AI products

Sources, fetched 2026-12-04:
- aiact-text: Regulation (EU) 2024/1689, the Artificial Intelligence Act, Articles 50, 99, 111 and 113 as amended by the "AI Omnibus" (in force 27 July 2026), from the AI Act Explorer at artificialintelligenceact.eu, which reproduces the Official Journal texts (EUR-Lex refused automated requests). Cited by article.
- aiact-ec: European Commission, "AI Act" policy page (shaping Europe's digital future), with the application timeline and the AI Omnibus.

These cards say what the text requires; they are not legal advice. High-risk systems (hiring, credit, education, critical infrastructure) carry far heavier duties that these cards do not cover. Data protection duties are in privacy.*.

### aiact.tell-users-and-mark-outputs
- phase: scale-and-stakes
- ask: If the product talks with people or generates text, images, audio or video, and is offered in the EU, do people learn they are dealing with an AI at the first interaction, are generated outputs marked in a machine-readable way, and are deep fakes or news-like generated text labelled when published?
- drives: A disclosure in the chat or voice interface at the first interaction; machine-readable marking (watermark or metadata) of what your generator produces, and whether marking from the underlying model survives your pipeline; labels on published deep fakes and public-interest text; knowing whether you are the provider (you built and offer the AI system) or a deployer (you use one).
- branches:
  - if the system interacts directly with people (a chatbot, a voice agent, an assistant that replies to customers) -> design it so people are informed they are interacting with an AI system, unless that is obvious to a reasonably well-informed, observant and circumspect person (Art. 50(1)).
  - if it generates synthetic audio, image, video or text -> the provider must mark the outputs in a machine-readable format, detectable as artificially generated or manipulated; the duty does not apply to assistive standard editing that does not substantially alter the input (Art. 50(2)).
  - if the generator was already on the market before 2 August 2026 -> the deadline for that marking was 2 December 2026, a transition added by the AI Omnibus (Art. 111(4)).
  - if you publish deep fakes, or AI-generated text meant to inform the public on matters of public interest -> the deployer must disclose it; for text, not where it went through human review or editorial control and someone holds editorial responsibility (Art. 50(4)).
  - in every case -> give the information clearly and distinguishably at the latest at the first interaction or exposure, and make it meet accessibility requirements (Art. 50(5)).
  - if you weigh the risk -> breaches of Article 50 carry fines up to €15 million or 3% of worldwide annual turnover, whichever is higher; for small and medium-sized companies and start-ups, whichever is lower (Art. 99(4), (6)).
  - if you build on a model provider's API -> [inferred] you are usually the provider of your own chatbot for Art. 50(1); for Art. 50(2), check whether the provider's marking reaches your users' files intact.
- skip when: [inferred] No users in the EU; an internal tool whose users obviously know they are using an AI.
- story: The AI Omnibus, proposed on 19 November 2025 and in force from 27 July 2026, moved the high-risk deadlines (Annex III uses to 2 December 2027, Annex I products to 2 August 2028) but left the transparency rules applying from 2 August 2026, adding only the December 2026 grace for marking by generators already on the market (aiact-ec; Art. 111(4); Art. 113).
- source: Regulation (EU) 2024/1689 (AI Act), section "Article 50" (also Articles 99, 111 and 113) [doc aiact-text]
- evidence: "are informed that they are interacting with an AI system"
