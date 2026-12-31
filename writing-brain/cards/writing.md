# Writing brain, batch 1: writing for a reader

Sources, fetched 2026-12-31 with plain curl, saved in the skill's sources/ folder (not shipped), cited as whole documents; quotes checked by `agents/researcher/findings/cite-audit/writing_audit.py`, results in `verified.tsv`:
- gopen-swan: Gopen and Swan, "The Science of Scientific Writing", American Scientist 78 (1990). The publisher's page refused automated requests; the copy checked is a retyped Word file (2011), not a scan of the article, hosted at https://cseweb.ucsd.edu/~swanson/papers/science-of-writing.pdf
- research-debt: Olah and Carter, "Research Debt", Distill (2017), https://distill.pub/2017/research-debt/
- plain-principles, plain-writing, plain-design, plain-test: US General Services Administration, "Plain language guide series", https://digital.gov/guides/plain-language
- pl-address-user, pl-must, pl-noun-strings, pl-definitions, pl-same-terms, pl-headings, pl-main-idea-first, pl-svo-close, pl-short-sentences: the Federal Plain Language Guidelines as archived by the GSA, https://github.com/GSA/plainlanguage.gov/tree/main/_pages/guidelines
- google-words, google-active-voice, google-short-sentences, google-paragraphs, google-audience, google-documents, google-lists: Google, "Technical Writing One", https://developers.google.com/tech-writing/one
- diataxis, diataxis-compass, diataxis-foundations, diataxis-tutorials, diataxis-how-to, diataxis-reference, diataxis-explanation: Procida, "Diátaxis", https://diataxis.fr/
- orwell: Orwell, "Politics and the English Language" (1946), https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/
- mensh-kording: Mensh and Kording, "Ten simple rules for structuring papers", PLOS Computational Biology 13(9) (2017), https://doi.org/10.1371/journal.pcbi.1005619

Recall before reading: experiments/writing-recall/batch1.md (W1–W20). Points marked [inferred] are the card author's. Related skills: plain-story (a story for a newcomer, with a check), research-legibility (terms used before they are defined), research-writing (claims that can be proved wrong), interp-writeup (research writeups). Each card's `check:` line says whether code could test its rule, for a later check.

### write.who-is-reading
- ask: Who will read this, what do they already know, and what do they need to know or do after reading it?
- drives: Which terms need explaining, which steps can be skipped, how long the piece is, and how much effort the writer spends on it.
- branches:
  - the reader knows less than the writer (almost always) -> write down what they need minus what they already have; experts skip steps that newcomers need (google-audience).
  - the reader is an expert in another field -> plain language does not mean writing down to them; write for what they know (plain-principles).
  - the piece has many readers -> the writer's effort is paid once and the reader's effort is paid by every reader, so time spent explaining is multiplied (research-debt).
  - judging your own draft -> you are the worst-placed person to judge it as a newcomer would; ask one (mensh-kording; see write.test-on-a-reader).
- skip when: [inferred] A note only the writer will read, or a reply to someone who asked in the field's own words.
- story: Olah and Carter's arithmetic, given in a footnote: a blog post read by over 100,000 people saves 30 hours of human time for every second it saves each reader (research-debt).
- source: Google, Technical Writing One [google-audience]; GSA, Plain language guide [plain-principles]; Olah and Carter [research-debt]; Mensh and Kording [mensh-kording]
- check: no; who the reader is has to be stated by a person (plain-story's step 1 asks for it).
- evidence:
  - "good documentation = knowledge and skills your audience needs to do a task − your audience's current knowledge and skills" [google-audience]
  - "Experts often suffer from **the curse of knowledge**, which means that their expert understanding of a topic ruins their explanations to newcomers." [google-audience]
  - "The first rule of plain language is: **write for your audience**." [plain-principles]
  - "One of the most common plain language myths is that you have to “dumb down” your content so that everyone can read it. That’s not true." [plain-principles]
  - "In these one-to-many cases, each member of the audience pays the cost of understanding, even though the cost of explaining stays the same." [research-debt]
  - "Christopher’s average blog post is read by over 100,000 people; if he can save each reader just one second, he’s saved humanity 30 hours." [research-debt]
  - "Because you are the world’s leading expert at exactly what you are doing, you are also the world’s least qualified person to judge your writing from the perspective of the naïve reader." [mensh-kording]

### write.point-in-the-title
- ask: Can the one main point be said in a sentence, and does the title (and the start of the piece) say it?
- drives: The title, the first paragraph, section headings, what gets cut.
- branches:
  - a paper or report -> focus it on one central contribution and say it in the title; success is a reader who can still tell a colleague the contribution a year later (mensh-kording).
  - results sections and figures -> write the chain of results as declarative statements and use them as subsection headings or figure titles (mensh-kording).
  - a technical document -> state its scope and what it does not cover, and answer the readers' essential questions at the start, since many will read only the first paragraph (google-documents).
  - the point will not fit in a sentence -> the story is not ready; see write.when-it-will-not-come-out.
- skip when: [inferred] Reference material that is looked up rather than read (see write.documentation-by-kind).
- story: Mensh and Kording's test that the outline is not ready: if the writer cannot describe a paper's whole outline to a colleague in a few minutes, a reader will not be able to either (mensh-kording).
- source: Mensh and Kording, Rules 1, 9 and 10 [mensh-kording]; Google, Technical Writing One [google-documents]
- check: partly; code can flag a title or heading with no verb (a topic, not a statement), but not whether it names the right point.
- evidence:
  - "Rule 1: Focus your paper on a central contribution, which you communicate in the title" [mensh-kording]
  - "Your communication efforts are successful if readers can still describe the main contribution of your paper to their colleagues a year after reading it." [mensh-kording]
  - "convert this into a sequence of declarative statements that become the headers of subsections within the results section (and/or the titles of figures)" [mensh-kording]
  - "if you, as the writer, cannot describe the entire outline of a paper to a colleague in a few minutes, then clearly a reader will not be able to" [mensh-kording]
  - "A good document begins by defining its scope." [google-documents]
  - "Imagine that your peers might only read the first paragraph of your document. Therefore, ensure that the start of your document answers your readers' essential questions." [google-documents]

### write.context-before-content
- ask: Does each paragraph, section and the whole piece give its context first, then the new material, then what follows from it, and where should the point come first instead?
- drives: The order of paragraphs and sections; first and last sentences of paragraphs; where conditions and exceptions go.
- branches:
  - default for a reader who will read on -> context, content, conclusion at every scale: the introduction, results and discussion of a paper, and the first, middle and last sentences of a paragraph; it stops readers asking "Why was I told that?" and "So what?" (mensh-kording).
  - an impatient reader -> the most exciting content first, as news articles do; Mensh and Kording reply that in a paper the title and abstract already put the content first, so the body can give context (mensh-kording).
  - a paragraph -> its opening sentence states its central point, because busy readers read opening sentences and skip the rest (google-paragraphs).
  - a sentence with a rule and its exceptions -> the rule first, then the exceptions; a sentence that starts with "except" makes the reader read it twice (pl-main-idea-first).
  - generally -> give context before asking the reader to take in anything new (gopen-swan).
- skip when: [inferred] Reference entries and lists of steps, whose order is fixed by the material.
- story: The plain-language guidelines' regulation that began "Except as described in paragraph (b)…": the reader has to decide whether to jump to paragraph (b) before knowing the rule it is an exception to (pl-main-idea-first).
- source: Mensh and Kording, Rule 3 [mensh-kording]; Google [google-paragraphs]; GSA archive [pl-main-idea-first]; Gopen and Swan [gopen-swan]
- check: partly; code can flag a sentence that opens with "Except" or a long conditional clause before its main clause.
- evidence:
  - "This structure reduces the chance that the reader will wonder “Why was I told that?” (if the context is missing) or “So what?” (if the conclusion is missing)." [mensh-kording]
  - "The C-C-C scheme that we advocate serves a more patient reader who is willing to spend the time to get oriented with the context." [mensh-kording]
  - "Applying C-C-C at the paragraph scale, the first sentence defines the topic or context, the body hosts the novel content put forth for the reader’s consideration, and the last sentence provides the conclusion to be remembered." [mensh-kording]
  - "Busy readers focus on opening sentences and sometimes skip over subsequent sentences." [google-paragraphs]
  - "When you start a sentence with an introductory phrase or clause beginning with "except," you almost certainly force the reader to reread your sentence." [pl-main-idea-first]
  - "In general, provide context for your reader before asking that reader to consider anything new." [gopen-swan]

### write.old-before-new
- ask: Does each sentence start with something the reader already has (and whose story it is) and end with the new thing it wants them to notice?
- drives: The order of words inside a sentence; whether consecutive sentences link up; where emphasis falls.
- branches:
  - the start of a sentence (the "topic position") -> put the old information that links back, and the person or thing whose story this is (gopen-swan).
  - the end of a sentence (the "stress position") -> put the new information you want emphasised; readers naturally stress what comes last (gopen-swan).
  - sentences that open with new material and end with old -> readers lose the thread and do not know whose story is being told; Gopen and Swan call this the No. 1 problem in American professional writing (gopen-swan).
  - a sentence with no old information at all -> the reader has to build the link themselves; often the writer left out a connection that seemed obvious to them (gopen-swan).
  - treating it as a rule -> they say it is a principle, not a rule, since every sentence carries old and new information in between (gopen-swan).
- skip when: [inferred] Single sentences that stand alone, such as a list item or a caption of one line.
- story: Gopen and Swan's account of why it happens: writers write left to right and rush to get the new thought down before it escapes, then add the linking material after it (gopen-swan).
- source: Gopen and Swan [gopen-swan]
- check: no; which information is old depends on what came before, so it needs a reader.
- evidence:
  - "It is a linguistic commonplace that readers naturally emphasize the material that arrives at the end of a sentence." [gopen-swan]
  - "Readers expect a unit of discourse to be a story about whoever shows up first." [gopen-swan]
  - "In our experience, the misplacement of old and new information turns out to be the No. 1 problem in American professional writing today." [gopen-swan]
  - "Put in the topic position the old information that links backward; put in the stress position the new information you want the reader to emphasize." [gopen-swan]
  - "Writers who do this consistently are attending more to their own need for unburdening themselves of their information than to the reader’s need for receiving the material." [gopen-swan]

### write.subject-near-verb
- ask: Does each sentence's subject reach its verb quickly, or do clauses sit between them?
- drives: Where qualifications, citations and parentheses go; whether one sentence becomes two.
- branches:
  - something long between subject and verb -> readers wait for the verb and treat everything in between as a less important interruption, even when it is the important part (gopen-swan).
  - a sentence loaded with conditions -> move the qualifications to the end or to another sentence; an "if" that says who is covered can go first (pl-svo-close).
- skip when: [inferred] Short sentences, where nothing can come between.
- story: Gopen and Swan's example sentence, in which the subject was separated from its verb by 23 words, more than half the sentence (gopen-swan).
- source: Gopen and Swan [gopen-swan]; GSA archive [pl-svo-close]
- check: not built; it needs a parser to find the subject and its verb (deferred in E-086).
- evidence:
  - "Readers expect a grammatical subject to be followed immediately by the verb." [gopen-swan]
  - "Anything of length that intervenes between subject and verb is read as an interruption, and therefore as something of lesser importance." [gopen-swan]
  - "is separated from its verb (“has been identified”) by 23 words, more than half the sentence" [gopen-swan]
  - "The natural word order of an English sentence is subject-verb-object." [pl-svo-close]

### write.action-in-the-verb
- ask: Is the action of each sentence its verb, or is it hidden in a noun with an empty verb beside it?
- drives: Word choice; sentence length; whether a sentence says who does what.
- branches:
  - a noun made from a verb, with a weak verb carrying it ("conduct an analysis of", "make an application") -> use the verb ("analyze", "apply") (plain-writing).
  - stock verb phrases (Orwell's "verbal false limbs": render inoperative, militate against) -> they save the writer choosing a verb and pad the sentence (orwell).
  - a string of nouns ("underground mine worker safety protection procedures development") -> past three nouns it becomes unreadable; open it up with prepositions and verbs (pl-noun-strings).
  - readers cannot find the action -> they misread who did what; Gopen and Swan found a passage where the key actions never appeared as verbs at all (gopen-swan).
- skip when: [inferred] When the noun is the established name of a thing (an "application" as a program, "authentication" as a step).
- story: The plain-language guide's pair: "We analyze data" against "We conduct an analysis of the data" (plain-writing).
- source: GSA [plain-writing]; Orwell [orwell]; GSA archive [pl-noun-strings]; Gopen and Swan [gopen-swan]
- check: yes, as a warning (`check.py`, E-086): a light verb before a noun made from a verb, and runs of five or more nouns and modifiers. It caught all 5 of the plain-language guide's labelled examples and none of their fixes; on the exemplar passages it flagged 10 times in 3,751 words, mostly not faults ("given moment", a mathematical noun phrase), so read each flag before changing anything.
- evidence:
  - "Readers expect the action of a sentence to be articulated by the verb." [gopen-swan]
  - "A hidden verb (or nominalization) is a verb converted into a noun." [plain-writing]
  - "Some have endings such as -ment, -tion, -sion, and -ance." [plain-writing]
  - "*Operators,* or *verbal false limbs*. These save the trouble of picking out appropriate verbs and nouns" [orwell]
  - "Once you get past three, the string becomes unbearable." [pl-noun-strings]

### write.active-or-passive
- ask: Should this sentence be active or passive, given who acts and whose story the paragraph tells?
- drives: Sentence form in instructions, requirements and explanations.
- branches:
  - instructions and requirements, where someone must do something -> active, naming who: "You must provide copies of your tax returns", not "Copies of tax returns must be provided" (plain-writing, pl-address-user).
  - technical writing in general -> the vast majority of sentences active (google-active-voice); Orwell: never passive where active will do (orwell).
  - the paragraph tells the story of the thing acted on -> the passive keeps it at the start of the sentence: "Pollen is dispersed by bees" is the better sentence in a paragraph about pollen (gopen-swan).
  - no actor but the rule itself -> the plain-language guide allows the passive (plain-writing).
  - this is a disagreement -> Orwell, Google and the plain-language guide say prefer active; Gopen and Swan say following that slavishly works no better than any other rule applied without thought. [inferred] They agree once the actor matters: instructions active; explanations follow whose story it is (write.old-before-new).
- skip when: [inferred] Never wholly; the question is cheap.
- story: The plain-language guide's verdict that passive voice hides who handles what and is one of the biggest problems with government writing (plain-writing).
- source: GSA [plain-writing]; GSA archive [pl-address-user]; Google [google-active-voice]; Orwell [orwell]; Gopen and Swan [gopen-swan]
- check: no (E-086): a passive detector flagged the exemplar passages more often (12.8 per 1,000 words) than the sources' bad examples (11.6), as Gopen and Swan's defence of the passive predicts; dropped from `check.py` (still run by `--all`).
- evidence:
  - "Active voice makes it clear who should do what." [plain-writing]
  - "Passive voice obscures who handles what and is one of the biggest problems with government writing." [plain-writing]
  - "In a few instances, passive voice may be appropriate." [plain-writing]
  - "The vast majority of sentences in technical writing should be in active voice." [google-active-voice]
  - "iv. Never use the passive where you can use the active." [orwell]
  - "“Pollen is dispersed by bees” is the superior sentence if it appears in a paragraph that intends to tell us a continuing story about pollen." [gopen-swan]
  - "Slavish adherence to them will succeed no better than has slavish adherence to avoiding split infinitives or to using the active voice instead of the passive." [gopen-swan]
  - "More than any other single technique, using "you" pulls users into the information and makes it relevant to them." [pl-address-user]

### write.one-idea-at-a-time
- ask: Does each sentence carry one idea, each paragraph one point, and each subject appear in one place?
- drives: Sentence length; when to split a sentence or turn it into a list; the order of sections.
- branches:
  - a sentence with several ideas or an embedded list -> split it, or make the list a list (google-short-sentences).
  - any unit, from sentence to section -> one function or one point (gopen-swan).
  - a subject that returns in several places -> cover it in one place; only the central idea should come back (mensh-kording, "avoiding zig-zag").
  - a sentence that will not shorten -> it often means the writer is not sure what they want to say (pl-short-sentences; see write.when-it-will-not-come-out).
- skip when: [inferred] A deliberate long sentence that stays on one chain of thought; length alone is not the fault.
- story: Google's comparison: as a program statement does one task, a sentence should carry one idea (google-short-sentences).
- source: Google [google-short-sentences]; Gopen and Swan [gopen-swan]; Mensh and Kording, Rule 4 [mensh-kording]; GSA archive [pl-short-sentences]
- check: as a note only (`check.py`, E-086): sentences over 40 words, and two or more semicolons, caught all 3 labelled examples but also sentences by Darwin, Einstein, Feynman and the King James Bible; length alone is not the fault, so a flag asks whether the sentence stays on one idea.
- evidence:
  - "Focus each sentence on a single idea, thought, or concept." [google-short-sentences]
  - "Just as statements in a program execute a single task, sentences should execute a single idea." [google-short-sentences]
  - "every unit of discourse, no matter the size, should serve a single function or make a single point" [gopen-swan]
  - "Only the central idea of the paper should be touched upon multiple times." [mensh-kording]
  - "Express only one idea in each sentence. Long, complicated sentences often mean that you aren't sure about what you want to say." [pl-short-sentences]

### write.one-name-per-thing
- ask: Is each thing called by one name throughout, is each new term explained or avoided, and are acronyms and pronouns clear?
- drives: Vocabulary; glossaries; acronyms; whether to define a term or rewrite around it.
- branches:
  - the same thing under two names -> readers assume two things; keep one name, even if it repeats (google-words, pl-same-terms, mensh-kording).
  - a term the reader may not know -> link to an existing explanation or define it where it is introduced (google-words); or rewrite so the term is not needed, since definitions often cause more problems than they solve (pl-definitions). Plain-story's step 4 sides with rewriting.
  - acronyms -> Google: define only those much shorter than the term and used many times, and do not switch back and forth (google-words); Mensh and Kording: avoid them, so readers need not look back (mensh-kording). This is a disagreement; the papers rule is the stricter.
  - "it", "this", "that" -> replace with the noun when the reader could pick the wrong referent (google-words).
- skip when: [inferred] Never; a renamed term is the cheapest fault to fix.
- story: Google's analogy: rename a variable halfway through a method and the code will not compile; rename a term halfway through a document and the ideas will not compile in the reader's head (google-words).
- source: Google [google-words]; GSA archive [pl-same-terms, pl-definitions]; Mensh and Kording [mensh-kording]
- check: partly; `check.py` warns on an acronym used before it is spelled out (E-086: one flag in the exemplars, HTTPS); terms used before they are explained are research-legibility's census and plain-story's check; synonyms need a reader.
- evidence:
  - "If your document is introducing the term, define the term." [google-words]
  - "if you rename a term in the middle of a document, your ideas won’t compile (in your users’ heads)" [google-words]
  - "Do not cycle back-and-forth between the acronym and the expanded version in the same document." [google-words]
  - "Don't define acronyms that would only be used a few times." [google-words]
  - "You will confuse your audience if you use different terms for the same concept or object." [pl-same-terms]
  - "It's better to take the time to rewrite to avoid needing to define a bunch of terms." [pl-definitions]
  - "Resist the temptation to use a different word to refer to the same concept—doing so makes readers wonder if the second word has a slightly different meaning." [mensh-kording]
  - "Avoid abbreviations and acronyms so that readers do not have to go back to earlier sections to identify them." [mensh-kording]

### write.stale-phrases
- ask: Are the words chosen for what they mean here, or are they ready-made phrases, long words and figures of speech the writer has seen in print many times?
- drives: Word choice; cutting; metaphors.
- branches:
  - a figure of speech you are used to seeing in print -> replace it with what it stands for (orwell, rule i).
  - a long word where a short one will do; a word that can be cut -> use the short one; cut it (orwell, rules ii and iii).
  - a foreign phrase, scientific word or jargon word with an everyday equivalent -> use the everyday word (orwell, rule v).
  - following a rule would make the sentence worse -> break the rule (orwell, rule vi).
  - while writing each sentence -> ask what you are trying to say, what words will express it, what image will make it clearer, and whether that image is fresh (orwell).
- skip when: [inferred] Established technical terms with no everyday equivalent; these are names, not stale phrases.
- story: Orwell's note that "explore every avenue" and "leave no stone unturned" were killed off by the jeers of a few journalists, as his evidence that habits of language can be changed on purpose (orwell).
- source: Orwell, "Politics and the English Language" [orwell]
- check: no (E-086): Orwell's own lists of stock phrases and pretentious words caught his "modern English" Ecclesiastes but none of his five real specimens, whose staleness is in imagery no list holds; dropped from `check.py` (still run by `--all`).
- evidence:
  - "prose consists less and less of words chosen for the sake of their meaning, and more and more of phrases tacked together like the sections of a prefabricated hen-house" [orwell]
  - "i. Never use a metaphor, simile or other figure of speech which you are used to seeing in print." [orwell]
  - "ii. Never use a long word where a short one will do." [orwell]
  - "iii. If it is possible to cut a word out, always cut it out." [orwell]
  - "v. Never use a foreign phrase, a scientific word or a jargon word if you can think of an everyday English equivalent." [orwell]
  - "vi. Break any of these rules sooner than say anything outright barbarous." [orwell]
  - "A scrupulous writer, in every sentence that he writes, will ask himself at least four questions, thus: What am I trying to say? What words will express it? What image or idiom will make it clearer? Is this image fresh enough to have an effect?" [orwell]
  - "Two recent examples were *explore every avenue* and *leave no stone unturned*, which were killed by the jeers of a few journalists." [orwell]

### write.documentation-by-kind
- ask: Is this page a tutorial, a how-to guide, reference or explanation, and does it stay that one kind?
- drives: How documentation is split into pages; what each page leaves out; where explanation goes.
- branches:
  - the reader is learning (study) and the page directs action -> a tutorial: a lesson in which the author is responsible for the learner's success; keep explanation to a minimum (diataxis-tutorials).
  - the reader is working and the page directs action -> a how-to guide for a competent user with a goal, written from the user's need, not the tool's operations (diataxis-how-to).
  - the reader is working and needs facts -> reference: an austere description of the machinery, with nothing mixed in (diataxis-reference).
  - the reader is studying and needs understanding -> explanation: context and reasons (design decisions, history, technical constraints), prompted by a why question (diataxis-explanation).
  - deciding which -> the compass: does the content direct action or describe what is, and does it serve the development or the application of skill (diataxis-compass).
  - the common failure -> mixing kinds, especially tutorials and how-to guides, which are often confused (diataxis-how-to).
- skip when: [inferred] A single short README where one paragraph of each kind fits; split once a kind outgrows its paragraph.
- story: Diátaxis's cooking example: someone who wanted a recipe and got a cooking lesson is disappointed and annoyed (diataxis-how-to).
- source: Procida, Diátaxis [diataxis-compass, diataxis-tutorials, diataxis-how-to, diataxis-reference, diataxis-explanation, diataxis-foundations]
- check: no; the kind depends on the reader's situation.
- evidence:
  - "The Diátaxis compass is something like a truth-table or decision-tree of documentation." [diataxis-compass]
  - "There are only two dimensions, and they don’t just cover the entire territory, they define it." [diataxis-foundations]
  - "A lesson is a kind of contract between teacher and student, in which nearly all the responsibility falls upon the teacher." [diataxis-tutorials]
  - "A tutorial is not the place for explanation." [diataxis-tutorials]
  - "A how-to guide serves the work of the already-competent user, whom you can assume to know what they want to do, and to be able to follow your instructions correctly." [diataxis-how-to]
  - "**How-to guides are wholly distinct from tutorials**. They are often confused, but the user needs that they serve are quite different." [diataxis-how-to]
  - "Someone who expected to be provided with a recipe, and is given instead a cooking lesson, will be disappointed and annoyed." [diataxis-how-to]
  - "Reference guides are **technical descriptions** of the machinery and how to operate it." [diataxis-reference]
  - "Explanation deepens and broadens the reader’s understanding of a subject." [diataxis-explanation]

### write.headings-and-lists
- ask: Can a reader find what they need from the headings alone, and is material that has parts shown as a list or table?
- drives: Heading wording; lists; tables; how a long page is scanned.
- branches:
  - headings -> make them descriptive; questions as headings helped readers find information faster than noun-phrase headings in a study of rules for radios on boats (pl-headings, plain-design).
  - a sentence listing several items -> a list (google-short-sentences, plain-principles).
  - conditions that combine (if this and that, then which date) -> a table (pl-svo-close).
  - [inferred] headings that state findings -> see write.point-in-the-title.
- skip when: [inferred] Short pieces read straight through, such as a letter or a short note.
- story: The FCC study cited by the plain-language guidelines: readers found information much faster with question headings than with noun headings (pl-headings).
- source: GSA archive [pl-headings, pl-svo-close]; GSA [plain-design, plain-principles]; Google [google-short-sentences]
- check: partly; code can flag a heading of one or two nouns, or a sentence with an inline list of three or more items.
- evidence:
  - "In the FCC study of rules for radios on pleasure boats, people were able to find information much faster in the version that had questions as headings than in the version that had nouns or noun phrases as headings." [pl-headings]
  - "Write heading terms that are clear and descriptive." [plain-design]
  - "Use lists. They can help you convey detailed information quickly without overloading your readers." [plain-principles]

### write.when-it-will-not-come-out
- ask: When a passage will not come out clearly, is the problem the writing or the thinking under it?
- drives: Whether to keep editing sentences or go back to the work.
- branches:
  - revising for structure keeps stalling -> it may be exposing a gap in the argument; Gopen and Swan found that in most of their examples, revision revealed conceptual gaps that had to be filled with new material (gopen-swan).
  - a sentence that will not shorten -> the writer may not be sure what it says (pl-short-sentences).
  - an explanation that only polishes -> good explanation often transforms the idea, and can take as much understanding as the discovery (research-debt).
  - a field full of poor explanations -> research debt: missing explanation, undigested ideas, bad notation and noise, paid for by every reader (research-debt).
- skip when: [inferred] The point is already clear in one sentence and only the wording needs work.
- story: Gopen and Swan's closing finding: of their examples, only the first could be revised into a nearly finished passage; the rest needed connections the authors had never written down (gopen-swan).
- source: Gopen and Swan [gopen-swan]; GSA archive [pl-short-sentences]; Olah and Carter [research-debt]
- check: no.
- evidence:
  - "Improving the quality of writing actually improves the quality of thought." [gopen-swan]
  - "In all the other examples, revision revealed existing conceptual gaps and other problems that had been submerged in the originals by dysfunctional structures." [gopen-swan]
  - "Research debt is the accumulation of missing interpretive labor." [research-debt]
  - "good explanations often involve transforming the idea" [research-debt]
  - "**Poor Exposition** – Often, there is no good explanation of important ideas and one has to struggle to understand them." [research-debt]

### write.test-on-a-reader
- ask: Has someone from the intended audience read it and said back what it says, before it is final?
- drives: When drafts go out; who reads them; what is asked of them.
- branches:
  - a short page or document -> paraphrase testing: ask readers to say in their own words what it means (plain-test).
  - a long document or site where finding things matters -> usability testing (plain-test).
  - when -> as soon as there is enough to test, and at least twice (plain-test).
  - a paper -> get feedback and be ready to throw away whole paragraphs; rewriting is often faster than editing (mensh-kording).
- skip when: [inferred] Low-stakes notes; or when the writer is also the reader.
- story: Mensh and Kording's observation that rewriting whole paragraphs is often faster than editing them sentence by sentence (mensh-kording).
- source: GSA [plain-test]; Mensh and Kording, Rule 10 [mensh-kording]
- check: no; it needs a reader (plain-story's check is a first pass, not a substitute).
- evidence:
  - "Testing your content should be an integral part of your writing and planning process" [plain-test]
  - "Paraphrase testing: individual interviews, best for short web pages, short documents, and to test the questions on a survey." [plain-test]
  - "Plan to test at least twice." [plain-test]
  - "In many cases, trashing entire paragraphs and rewriting is a faster way to produce good text than incremental editing." [mensh-kording]
