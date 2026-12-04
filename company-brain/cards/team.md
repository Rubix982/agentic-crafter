# Company & product: leading the first team

Sources (local only; quotes checked by `company_audit.py`, results in `verified.tsv`):
- Books, from the user's library: five: Patrick Lencioni, *The Five Dysfunctions of a Team* (2002), cited by printed page; ship: L. David Marquet, *Turn the Ship Around!* (2012), whose PDF has no printed page numbers, cited by PDF page.
- Evidence, fetched 2026-12-04, cited as whole documents:
  - gallup-2025: Gallup, "Global Engagement Falls for the Second Time Since 2009" (22 April 2025), from the State of the Global Workplace 2025 report, https://www.gallup.com/workplace/659279/global-engagement-falls-second-time-2009.aspx.
  - anthropic-agents: Anthropic, "Building effective agents" (December 2024, since updated), https://www.anthropic.com/engineering/building-effective-agents.
- Added R-091: drive: Daniel H. Pink, *Drive* (2009), from the user's library, cited by PDF page; kuvaas-2025: Bård Kuvaas & Haien Ding, "Pay for performance and employee outcomes: The mediating roles of controlling and informational perceptions of pay", *Journal of Occupational and Organizational Psychology* 98(3), e70055 (2025), quoted from the authors' preprint, fetched 2026-12-04.
- Added R-093: lopp: Michael Lopp, *Managing Humans* (Apress edition), chapter 6 "The Update, the Vent, and the Disaster", from the user's library, cited by PDF page. gallup-2025 as above.

### company.team-trust-and-conflict
- dial: keep the peace ↔ argue openly, then commit
- ask: Once there are a few people, do they admit mistakes and argue about the hard questions in the room, and does everyone commit to the decision afterwards, including those who argued against it?
- schools:
  - The Five Dysfunctions of a Team (pp. 196–197): the trust a team needs is vulnerability-based: members admit weaknesses, skill gaps, mistakes and requests for help, confident these will not be used against them. Without it they hide mistakes, hesitate to ask for help, hold grudges and dread meetings.
  - The Five Dysfunctions of a Team (p. 204): teams that fear conflict have boring meetings, let back-channel politics and personal attacks thrive, and ignore the controversial topics that matter most.
  - The Five Dysfunctions of a Team (p. 207): commitment comes from clarity and buy-in, not consensus. People do not need to get their way to support a decision; they need to know they were heard. The two great enemies of commitment are the wish for consensus and the need for certainty.
- 2025–2026 evidence:
  - Gallup (April 2025, from its global survey): the share of engaged employees fell from 23% to 21% in 2024, and the fall was concentrated in managers, whose engagement dropped from 30% to 27% while individual contributors stayed at 18%; Gallup estimates the cost at $438 billion in lost productivity (gallup-2025). This changes where to look: the person expected to build trust and draw out conflict is the one disengaging fastest. [inferred]
- then vs now: [inferred] Lencioni's model is about a leadership team in one room. A 2026 founding team is often two or three people plus AI tools, with the founder doing the managing on top of the building, which is the role Gallup finds most strained. The model still applies; the founder's own engagement is part of it.
- choose when:
  - if meetings are quiet and decisions get reopened later -> the conflict is happening outside the room; ask for disagreement explicitly before deciding (five p. 204).
  - if a decision waits for everyone to agree, or for more certainty -> decide, say who disagreed and why, and commit as a team; buy-in does not require agreement (five p. 207).
  - if no one admits mistakes -> the leader goes first, by admitting their own (five pp. 196–197). [inferred: "goes first" is the card writer's reading of the book's advice]
  - if you are the only manager and also build most of the product -> watch your own engagement; the 2024 drop was largest among managers (gallup-2025).
- niche:
  - Trust as vulnerability, not as reliability: knowing a colleague does good work is not the trust Lencioni means (five p. 196).
  - Consensus and certainty named as the two causes of weak commitment (five p. 207).
- caution: Lencioni's book is a fable with a model attached; Gallup's figures are survey-based and global, not specific to startups.
- evidence:
  - "The vulnerabilities I’m referring to include weaknesses, skill deficiencies, interpersonal shortcomings, mistakes, and requests for help." [five p. 196]
  - "commitment is a function of two things: clarity and buy-in" [five p. 207]
  - "Manager engagement fell from 30% to 27%" [gallup-2025]

### company.give-control
- dial: give orders ↔ give control
- ask: As people (and AI agents) take on work, who decides: do they ask permission and wait for orders, or state what they intend to do and act unless stopped; and do they have the competence and the clarity to be trusted with that?
- schools:
  - Turn the Ship Around! (pdf p. 93): on the submarine Santa Fe, officers stopped asking for orders and instead said "I intend to …", and the captain answered "Very well". Marquet calls it a minor trick of language that profoundly shifted ownership of the plan to the officers. One limit was kept: it applied only when the captain was awake.
  - Turn the Ship Around! (pdf p. 131): giving control without first building competence failed: "control without competence is chaos". Control has to come with competence (technical knowledge) and clarity (shared purpose).
- 2025–2026 evidence:
  - Anthropic's guidance on building agents describes agents that work from the environment's feedback at each step and "pause for human feedback at checkpoints or when encountering blockers" (anthropic-agents). That is Marquet's protocol applied to software: the agent states what it intends, and the person approves or stops it. [inferred]
  - The company brain's decide.circle-of-competence card records the failure Marquet warns of: a product built by AI tools for a founder who could not judge the access controls (Moltbook, 2026).
- then vs now: [inferred] Marquet wrote about people. In 2026 the first "crew" a solo founder delegates to is often a set of AI agents, and the same two conditions decide whether delegation works: the delegate states its intent before acting, and someone with the competence to judge the intent reads it.
- choose when:
  - if people keep asking for permission -> have them state "I intend to …" and answer "very well" unless there is a reason not to (ship pdf p. 93).
  - if you hand over a decision the person (or the tool) cannot yet judge -> build the competence first, or keep the decision; control without competence is chaos (ship pdf p. 131).
  - if you delegate to an AI agent -> require it to state its plan at checkpoints, and review those checkpoints yourself where you have the competence, or get a reviewer where you do not (anthropic-agents; decide.circle-of-competence). [inferred]
  - if you worry about losing track -> keep a narrow exception, as Marquet did ("only when I was awake"), rather than taking control back (ship pdf p. 93).
- niche:
  - The wording change itself was the mechanism; Marquet stopped giving orders (ship pdf p. 93).
  - The captain was the one who found it hardest, and added the "only when awake" rule (ship pdf p. 93).
  - Marquet's failed first attempt: control given before competence (ship pdf p. 131).
- caution: one submarine's story, told by its captain; the application to AI agents is the card writer's.
- evidence:
  - "it profoundly shifted ownership of the plan to the officers" [ship p. 93]
  - "Control without competence is chaos." [ship p. 131]
  - "Agents can then pause for human feedback at checkpoints or when encountering blockers." [anthropic-agents]

### company.pay-and-motivation
- dial: pay for targets (if-then bonuses) ↔ fair base pay plus autonomy
- ask: How will the first employees and contractors be paid: a bonus tied to targets (features shipped, deals closed, hours), or fair, adequate pay with freedom over how the work is done; and how will people read the pay: as control or as information about how well they are doing?
- schools:
  - Drive (pdf p. 33): the starting point is that baseline rewards (wages, salaries, benefits) are adequate and fair; without a healthy baseline, motivation of any sort is difficult and often impossible. Fair pay "takes the issue of money off the table" so people can focus on the work itself (pdf p. 42).
  - Drive (pdf p. 25): in Glucksberg's candle problem, which needs a new way of seeing rather than a set procedure, people offered cash for speed took longer than people with no reward (pdf p. 33).
  - Drive (pdf p. 32): the "seven deadly flaws" of carrots and sticks: they can extinguish intrinsic motivation, diminish performance, crush creativity, crowd out good behaviour, encourage cheating, shortcuts and unethical behaviour, become addictive, and foster short-term thinking.
  - Drive (pdf p. 36): where "if-then" rewards are a mistake, use "now that" rewards, given unexpectedly after the work is done, which are less likely to be felt as the reason for the work.
  - Drive (pdf p. 48): Atlassian's 24-hour "FedEx Days" grew into letting developers spend 20 percent of their time on projects of their choice for six months, as a bet on autonomy.
- 2025–2026 evidence:
  - Kuvaas & Ding (2025), three field studies (952, 819 and 256 participants): performance pay was associated with both favourable and unfavourable outcomes. When people perceived the pay as controlling, it went with lower autonomous motivation, more job anxiety and more intention to quit; when they perceived it as information about their performance, it went with higher autonomous motivation and less intention to quit. Among 256 estate agents on a high-powered pay plan, the controlling perception went with more anxiety and turnover intention (kuvaas-2025).
- then vs now: [inferred] Pink's case is mostly against contingent rewards for creative work. The 2025 studies make it conditional: what matters is whether pay is read as control or as feedback. For a small team building with AI tools, where output counts (lines, tickets, features) are easier than ever to inflate, a bonus on output is the kind most likely to be read as control and to invite the shortcuts Pink lists.
- choose when:
  - if base pay is below what people need or below market -> fix that first; nothing else works without it (drive p. 33).
  - if the work is creative or needs judgement (product, design, architecture) -> avoid if-then bonuses on targets; give autonomy and, if you reward, do it after the fact (drive pp. 32, 36).
  - if you do use performance pay -> make it informative (tell people what it says about their competence and progress) rather than a lever, and watch for anxiety and turnover (kuvaas-2025).
  - if the work is routine and follows a prescribed set of rules -> if-then rewards can be an option there; Glucksberg's reward group solved faster once the task was made routine (drive pp. 33–34).
- niche:
  - Pink's list says contingent rewards "can become addictive" and "foster short-term thinking", not only that they fail to motivate (drive p. 32).
  - The 2025 paper finds performance pay can raise autonomous motivation, through the informational route; it is not simply harmful (kuvaas-2025).
- caution: Drive popularises laboratory studies, many with students; Kuvaas & Ding are field surveys of employees, which show associations, not causes, and the card quotes their preprint rather than the published version.
- evidence:
  - "it takes the issue of money off the table" [drive p. 42]
  - "They can foster short-term thinking." [drive p. 32]
  - "our research suggests that PFP has both favourable and unfavourable perceptions" [kuvaas-2025]

### company.one-on-ones
- dial: status meetings ↔ a regular conversation that is theirs
- ask: Does each person on the team get a fixed, regular one-on-one with the founder, and is it spent on project status or on what they would not raise anywhere else?
- schools:
  - Managing Humans (pdf p. 38): business is noisy, and the chatter buries the individual voice unless someone pays attention; the manager's job in a one-on-one is "to give the smallest voice a chance to be heard", starting with "How are you?". Hold it at the same time each week.
  - Managing Humans (pdf p. 39): always do it, because "each time you bail on a one-on-one, the person you're managing hears, 'You don't matter'"; give it at least 30 minutes, since a meaningful conversation takes time.
  - Managing Humans (pdf p. 40): three kinds: the Update, which most people count as a success and Lopp does not ("A one-on-one is not a project meeting"); the Vent; and the Disaster. The worst answer to the opening question is the quiet one, with something hidden in it.
  - Managing Humans (pdf pp. 41–43): when it turns into status, listen harder for something to explore, or bring your own current problem to discuss; in a Vent, let it run, but cut a rant that only restates the problem; in a Disaster, stay calm and say nothing until the emotion passes.
- 2025–2026 evidence:
  - Gallup (April 2025): manager engagement fell from 30% to 27% in 2024 while individual contributors stayed at 18%, and Gallup says the best organisations put manager training and development at the centre of their strategy (gallup-2025).
- then vs now: [inferred] Lopp wrote for managers of large engineering groups. A 2026 founder may manage two or three people, often remotely, plus a set of AI agents; the agents need checkpoints (see company.give-control), but the people still need the weekly half hour, and it is the first thing a busy founder drops.
- choose when:
  - if one-on-ones keep getting moved -> fix a weekly time and keep it; moving them tells people they don't matter (lopp p. 39).
  - if every one-on-one is a status report -> move status to written updates and use the meeting for what isn't in them (lopp p. 40).
  - if someone answers "fine" and goes quiet -> treat the quiet answer as the one to follow up (lopp p. 40).
  - if you have more people than time for half an hour each -> you have more reports than you can manage; that is a team-shape problem, not a scheduling one (lopp p. 39).
- niche:
  - Lopp's view that "those 15 people don't work for you; you work for them" (lopp p. 39).
  - The rant, a vent that wants no help, is the one case where Lopp says to interrupt (lopp p. 42).
- caution: Managing Humans is one manager's experience, told with humour; Gallup's figures are global survey results, not about startups.
- evidence:
  - "each time you bail on a one-on-one, the person you’re managing hears, “You don’t matter.”" [lopp p. 39]
  - "A one-on-one is not a project meeting." [lopp p. 40]
  - "The best organizations Gallup has studied put manager training and development at the center of their strategy." [gallup-2025]
