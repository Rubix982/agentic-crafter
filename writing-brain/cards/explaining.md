# Writing brain, batch 2: how classic papers and math books describe hard problems simply

Sources, fetched 2026-12-31 with plain curl, saved in the skill's sources/ folder (not shipped), cited as whole documents; quotes checked character for character by `agents/researcher/findings/cite-audit/writing_audit.py`, results in `verified.tsv`. Which copy was checked matters, so each is named:
- darwin: Darwin, On the Origin of Species (1859, first edition), Project Gutenberg eBook 1228, https://www.gutenberg.org/ebooks/1228
- einstein: Einstein, "On the Electrodynamics of Moving Bodies" (1905), English translation by W. Perrett and G. B. Jeffery (1923), https://www.fourmilab.ch/etexts/einstein/specrel/www/
- shannon: Shannon, "A Mathematical Theory of Communication", Bell System Technical Journal (1948); the copy checked is the 1998 re-typeset reprint hosted at https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf
- feynman: Feynman, "There's Plenty of Room at the Bottom", Engineering and Science (February 1960), Caltech's scan at https://calteches.library.caltech.edu/1976/1/1960Bottom.pdf; the scan has no text, so the quoted passages were transcribed from the page images and the OCR is kept only for reading
- knuth: Knuth, Larrabee and Roberts, Mathematical Writing (Stanford report STAN-CS-88-1193, 1987; MAA Notes 14, 1989), https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf; includes Paul Halmos's guest lecture
- axler: Axler, Linear Algebra Done Right, fourth edition (2024, open access, CC BY-NC 4.0; version of 21 December 2026), https://linear.axler.net/LADR4e.pdf
- turing: Turing, "Computing Machinery and Intelligence", Mind 59 (1950), https://doi.org/10.1093/mind/LIX.236.433; the copy checked is the user's, a retyped Word file with visible typing errors (such as "apart front the" and 10⁹ printed as "109"), so only passages free of visible errors are quoted
- watson-crick: Watson and Crick, "Molecular Structure of Nucleic Acids", Nature 171, 737-738 (1953), https://doi.org/10.1038/171737a0; the copy checked is the user's scan of the printed pages, with the quoted passages transcribed from the page images
- zoom-in: Olah, Cammarata, Schubert, Goh, Petrov and Carter, "Zoom In: An Introduction to Circuits", Distill (2020), https://distill.pub/2020/circuits/zoom-in/

Turing and Watson and Crick were added on 2026-12-31 from copies the user supplied (the publishers had refused automated requests). Recall before reading: experiments/writing-recall/batch2.md (X1–X16). Points marked [inferred] are the card author's. These cards sit beside the guide cards (write.*): a guide card says what to do; each card here shows a text that did it, with a hard subject.

### explain.state-the-problem-first
- ask: Before any detail, can the problem (not yet the answer) be said in one plain sentence, and is that sentence the first thing the reader meets?
- drives: The opening sentence or paragraph; what the rest of the piece is measured against.
- branches:
  - a new theory or field -> name the problem in everyday terms before any formalism: Shannon reduces communication to reproducing at one place a message chosen at another (shannon); Feynman names his subject in one sentence before the examples (feynman).
  - a theory that needs an argument -> state the whole argument in one sentence early, then spend the book on it: Darwin's Introduction gives natural selection in one sentence (darwin).
  - a textbook -> say what the main goal of the subject is, so each chapter can be placed against it (axler).
  - [inferred] the sentence cannot be written -> see write.when-it-will-not-come-out.
- skip when: [inferred] Reference material and short answers to a question the reader already asked.
- story: Darwin's single sentence in the Introduction, which holds overpopulation, the struggle for existence, slight profitable variation and "naturally selected", the whole theory before any of its evidence (darwin).
- source: Shannon 1948 [shannon]; Feynman 1959 [feynman]; Darwin 1859 [darwin]; Axler [axler]
- check: no; whether a sentence states the problem needs a reader.
- evidence:
  - "The fundamental problem of communication is that of reproducing at one point either exactly or approximately a message selected at another point." [shannon]
  - "What I want to talk about is the problem of manipulating and controlling things on a small scale." [feynman]
  - "As many more individuals of each species are born than can possibly survive; and as, consequently, there is a frequently recurring struggle for existence, it follows that any being, if it vary however slightly in any manner profitable to itself, under the complex and sometimes varying conditions of life, will have a better chance of surviving, and thus be *naturally selected*." [darwin]
  - "a new route opens to the main goal of linear algebra—understanding the structure of linear operators" [axler]

### explain.start-from-a-case
- ask: Is there one concrete case (an experiment, an object, an everyday act) that shows the reader the problem before the theory does?
- drives: The first example; whether the reader sees why the problem exists.
- branches:
  - the problem is a contradiction in current theory -> show the case where it bites: Einstein opens with a magnet and a conductor, where what is observed depends only on their relative motion but the theory of the day explains the two cases differently (einstein).
  - a basic word turns out to be unclear -> define it through something the reader does: Einstein explains what "time" means through a train arriving and the hand of a watch (einstein).
  - the scale is beyond intuition -> pick an object the reader can picture: Feynman's encyclopaedia on the head of a pin (feynman).
  - an unfamiliar kind of claim -> borrow a precedent from another field: "Zoom In" sets its claims beside Schwann's 1839 claims about cells (zoom-in).
- skip when: [inferred] A reader who already holds the case; repeating it costs them time.
- story: Einstein's 1905 paper begins not with postulates but with a magnet and a conductor, an asymmetry any physicist of the time had seen, and only then raises the postulates that remove it (einstein).
- source: Einstein 1905 [einstein]; Feynman 1959 [feynman]; Olah et al. 2020 [zoom-in]
- check: no.
- evidence:
  - "Take, for example, the reciprocal electrodynamic action of a magnet and a conductor. The observable phenomenon here depends only on the relative motion of the conductor and the magnet, whereas the customary view draws a sharp distinction between the two cases in which either the one or the other of these bodies is in motion." [einstein]
  - "If, for instance, I say, “That train arrives here at 7 o'clock,” I mean something like this: “The pointing of the small hand of my watch to 7 and the arrival of the train are simultaneous events.”" [einstein]
  - "*Why cannot we write the entire 24 volumes of the Encyclopaedia Brittanica on the head of a pin?*" [feynman]
  - "The cell is the unit of structure, physiology, and organization in living things." [zoom-in]

### explain.set-aside-what-does-not-matter
- ask: What will the explanation deliberately leave out, and does it say so, and why, before the reader wonders?
- drives: Scope; which questions the reader may stop holding in mind.
- branches:
  - a familiar notion that would distract -> name it and set it aside in a sentence: Shannon puts meaning aside as irrelevant to the engineering problem and keeps only that a message is one chosen from a set (shannon).
  - a concept the new account does not need -> say it will prove superfluous, and why: Einstein on the ether (einstein).
  - [inferred] the set-aside part is what the reader cares about most -> say where it is treated, or that it is not; silence reads as an oversight.
- skip when: [inferred] Nothing the reader expects is being left out.
- story: Shannon's two sentences that set meaning aside, which made information measurable at all; the theory that followed applies to any message because it never asks what the message says (shannon).
- source: Shannon 1948 [shannon]; Einstein 1905 [einstein]; compare write.point-in-the-title (stating scope and non-scope)
- check: no.
- evidence:
  - "These semantic aspects of communication are irrelevant to the engineering problem. The significant aspect is that the actual message is one selected from a set of possible messages." [shannon]
  - "The introduction of a “luminiferous ether” will prove to be superfluous inasmuch as the view here to be developed will not require an “absolutely stationary space” provided with special properties" [einstein]

### explain.ask-what-it-must-do
- ask: Before giving a definition or formula, has the reader been shown the question it answers and the properties any answer would need?
- drives: The order of definition and motivation; whether a formula arrives as an answer or as a decree.
- branches:
  - a new quantity -> ask the question in words, list what any measure must satisfy, then show the formula is the only one that does (shannon).
  - a derivation the reader need not follow -> say what it is for: Shannon says his uniqueness theorem is "in no way necessary" and that the definitions are justified by what they lead to (shannon).
  - a definition that has no motivation yet -> say so; Knuth's notes count definition "by decree" as the riskier kind (knuth).
- skip when: [inferred] Standard definitions the reader already has.
- story: Shannon's entropy: three plain requirements (continuous; growing with the number of equally likely choices; consistent when a choice is split into two), then the theorem that only one formula meets them, then the admission that the theorem is there for plausibility, not necessity (shannon).
- source: Shannon 1948 [shannon]; Knuth et al. [knuth]
- check: no.
- evidence:
  - "Can we find a measure of how much “choice” is involved in the selection of the event or of how uncertain we are of the outcome?" [shannon]
  - "it is reasonable to require of it the following properties" [shannon]
  - "This theorem, and the assumptions required for its proof, are in no way necessary for the present theory. It is given chiefly to lend a certain plausibility to some of our later definitions. The real justification of these definitions, however, will reside in their implications." [shannon]
  - "12. Motivate the reader for what follows." [knuth]
  - "Definition 1 is motivated only by decree; this is somewhat riskier." [knuth]

### explain.do-the-arithmetic
- ask: Can the claim be made concrete with a short calculation the reader can follow, using numbers they can picture?
- drives: Whether a claim of possibility is believed; which numbers appear and what they are compared with.
- branches:
  - "this is possible" -> show the arithmetic: Feynman goes from a pin's head to 25,000 diameters to the size of a printed dot to 32 atoms across, so the reader can check every step (feynman).
  - a number the reader cannot picture -> compare it to one they can (the head of a pin, the dot in a half-tone picture) (feynman); plain-story's step 5 asks the same of every number.
  - a goal for others to reach -> set it as a measurable target: Feynman's two $1,000 prizes, each with its size stated (feynman).
- skip when: [inferred] When the numbers are the reader's own and already familiar.
- story: Feynman's encyclopaedia on a pin, which turns "a staggeringly small world" into a reduction of 25,000 times and dots of 1,000 atoms each (feynman).
- source: Feynman 1959 [feynman]
- check: partly; plain-story's check flags numbers with nothing to compare them with.
- evidence:
  - "Let’s see what would be involved. The head of a pin is a sixteenth of an inch across. If you magnify it by 25,000 diameters, the area of the head of the pin is then equal to the area of all the pages of the Encyclopaedia Brittanica." [feynman]
  - "This, when you demagnify it by 25,000 times, is still 80 angstroms in diameter — 32 atoms across, in an ordinary metal. In other words, one of those dots still would contain in its area 1,000 atoms." [feynman]
  - "It is my intention to offer a prize of $1,000 to the first guy who can take the information on the page of a book and put it on an area 1/25,000 smaller in linear scale in such manner that it can be read by an electron microscope." [feynman]

### explain.choose-the-route-that-shows-why
- ask: Of the routes to a result, does the one chosen show the reader why it is true, or only that it is?
- drives: The order of a textbook or proof; which tool proves the main result.
- branches:
  - the standard route goes through machinery the reader cannot motivate -> find a route that avoids it, even if that reorders the subject: Axler proves eigenvalues exist without determinants and moves determinants to the end (axler).
  - a proof with one idea -> let the idea carry it: Axler's proof that every operator on a complex space has an eigenvalue starts from a count, n + 1 vectors in an n-dimensional space (axler).
  - [inferred] the shorter route hides the reason -> prefer the one that shows it and say why the usual route was left.
- skip when: [inferred] The reader needs the standard route because later work builds on it.
- story: Axler's preface on determinants, "difficult, nonintuitive, and often defined without motivation", and the "tortuous (torturous?) path" they force on the proof that eigenvalues exist (axler).
- source: Axler, Linear Algebra Done Right, preface and 5.19 [axler]
- check: no.
- evidence:
  - "Determinants are difficult, nonintuitive, and often defined without motivation." [axler]
  - "This tortuous (torturous?) path gives students little feeling for why eigenvalues exist. In contrast, the simple determinant-free proofs presented here (for example, see 5.19) offer more insight." [axler]
  - "Every operator on a finite-dimensional nonzero complex vector space has an eigenvalue." [axler]
  - "is not linearly independent, because 𝑉 has dimension 𝑛 and this list has length 𝑛 + 1" [axler]

### explain.words-around-symbols
- ask: Do words carry the argument, with symbols placed inside sentences that a reader can read aloud?
- drives: How formulas are introduced; sentence openings; whether a page is a list of formulas or an explanation.
- branches:
  - a sentence would start with a symbol -> start it with a word (knuth, rule 2).
  - logical symbols in running text (⇒, ∀, ∃) -> use the words, except in works on logic (knuth, rule 3).
  - a sequence of formulas -> tie them together with a running commentary (knuth, rule 10).
  - a definition -> state it twice, in complementary ways (knuth, rule 11).
  - notation in general -> Halmos, as reported in the course: the best notation is no notation; his two rules were to organise the material and not distract the reader (knuth).
- skip when: [inferred] Works on logic, and reference tables of formulas.
- story: Knuth's minicourse handout, whose numbered rules each come with a bad and a good version, such as "xn − a has n distinct zeroes" against "The polynomial xn − a has n distinct zeroes" (knuth).
- source: Knuth, Larrabee and Roberts, Mathematical Writing [knuth]; compare research-writing's words-before-symbols ladder
- check: yes, partly; code can flag a sentence that starts with a symbol and logical symbols in running text.
- evidence:
  - "2. Don’t start a sentence with a symbol." [knuth]
  - "Don’t use the symbols . . , ⇒, ∀, ∃, 3; replace them by the corresponding words." [knuth]
  - "10. Don’t use the style of homework papers, in which a sequence of formulas is merely listed. Tie the concepts together with a running commentary." [knuth]
  - "11. Try to state things twice, in complementary ways, especially when giving a definition." [knuth]
  - "Paul Halmos telling us that the best notation is no notation (write mathematics as you would speak it!)" [knuth]
  - "Do organize material. Do not distract the reader." [knuth]
  - "Perhaps the most important principle of good writing is to keep the reader uppermost in mind: What does the reader know so far? What does the reader expect next and why?" [knuth]

### explain.claims-that-could-be-wrong
- ask: Are the central claims stated plainly enough to be proved wrong, marked as speculative where they are, and are the strongest objections given their full force?
- drives: How claims are worded and numbered; whether objections get their own place; how confident the prose sounds.
- branches:
  - claims ahead of the evidence -> state a strong version, numbered, and call them speculative; "Zoom In" sets its three claims beside Schwann's three, the third of which was wrong (zoom-in).
  - a theory with known objections -> state them at full strength and answer them: Darwin's recapitulation opens by granting that "many and grave objections" exist (darwin).
  - a long argument -> recapitulate it at the end for the reader (darwin).
  - a proposal that may not survive -> offer it as a suggestion, say plainly what would test it and that it has not passed yet, and state its largest implication once, without pressing it: Watson and Crick (watson-crick).
  - a belief ahead of the evidence -> say it is a conjecture, and say why conjectures are still worth stating; then take the opposing opinions one by one: Turing answers nine, each under its own heading (turing).
- skip when: [inferred] Settled results, where marking them speculative would mislead.
- story: Watson and Crick's letter of 1953, which calls its structure a suggestion, says it "must be regarded as unproved", and gives the copying mechanism for genetic material a single sentence (watson-crick). Also Olah and colleagues' choice to open their programme with Schwann's cell theory, including the claim that "turned out to be horribly wrong", as the model for saying something strong that might be false (zoom-in).
- source: Olah et al. 2020 [zoom-in]; Darwin 1859, chapter XIV [darwin]; Watson and Crick 1953 [watson-crick]; Turing 1950 [turing]; compare research-writing (claims that can be proved wrong)
- check: no.
- evidence:
  - "The third is likely not familiar, since it turned out to be horribly wrong." [zoom-in]
  - "We believe there’s a lot of value in articulating a strong version of something one may believe to be true, even if it might be false like Schwann’s third claim." [zoom-in]
  - "Features are the fundamental unit of neural networks. They correspond to directions." [zoom-in]
  - "These claims are deliberately speculative." [zoom-in]
  - "As this whole volume is one long argument, it may be convenient to the reader to have the leading facts and inferences briefly recapitulated." [darwin]
  - "That many and grave objections may be advanced against the theory of descent with modification through natural selection, I do not deny. I have endeavoured to give to them their full force." [darwin]
  - "We wish to suggest a structure for the salt of deoxyribose nucleic acid (D.N.A.)." [watson-crick]
  - "So far as we can tell, it is roughly compatible with the experimental data, but it must be regarded as unproved until it has been checked against more exact results." [watson-crick]
  - "It has not escaped our notice that the specific pairing we have postulated immediately suggests a possible copying mechanism for the genetic material." [watson-crick]
  - "Provided it is made clear which are proved facts and which are conjectures, no harm can result. Conjectures are of great importance since they suggest useful lines of research." [turing]
  - "I now proceed to consider opinions opposed to my own." [turing]

### explain.replace-a-vague-question
- ask: Is the question being asked one that can be answered at all, and if not, can it be replaced by a closely related question that can be tested?
- drives: What the piece claims to answer; whether a debate over words becomes an experiment.
- branches:
  - the question turns on words with no agreed meaning ("think", "understand", "intelligent") -> do not define the words by how people use them; replace the question with a closely related one in plain, unambiguous terms that can be tested: Turing's imitation game (turing).
  - the replacement is made -> state a prediction in it with numbers someone could check: Turing's fifty years, an average interrogator, 70 per cent, five minutes (turing).
  - the old question still matters to readers -> say what you now think of it, plainly: Turing calls it "too meaningless to deserve discussion" (turing).
  - [inferred] a replacement that drifts too far from the original -> it answers a different question; say how the two are related, or readers will take the answer back to the old question.
- skip when: [inferred] The question already names something observable.
- story: Turing's opening, which takes "Can machines think?", rejects settling it by how the words are commonly used ("a Gallup poll"), and puts a game with an interrogator in its place, then commits to a dated, numerical prediction about that game (turing).
- source: Turing 1950, sections 1 and 6 [turing]; compare explain.ask-what-it-must-do and research-writing (claims that can be proved wrong)
- check: no.
- evidence:
  - "I propose to consider the question, "Can machines think?"" [turing]
  - "Instead of attempting such a definition I shall replace the question by another, which is closely related to it and is expressed in relatively unambiguous words." [turing]
  - "make them play the imitation game so well that an average interrogator will not have more than 70 per cent chance of making the right identification after five minutes of questioning" [turing]
  - "The original question, "Can machines think?" I believe to be too meaningless to deserve discussion." [turing]
