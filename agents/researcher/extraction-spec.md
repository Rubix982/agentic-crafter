# Extraction spec — greenfield design question cards (R-001)

## What we want

The situation is **designing a new software system from scratch**: someone
describes a product in plain business terms and an architect has to decide how
to build it. We want the questions from each book that a strong architect would
ask at that moment — questions whose answer changes the design.

A card is one such question, with the conditions around it. The book's value is
in the specifics: when the author says a practice applies and when it doesn't,
what the alternatives are, concrete failure stories, numbers. Generic advice
anyone could write ("think about scalability") is worth little. Prefer what is
specific to this book.

Do NOT write cards about code-level style (naming, function size, formatting).
Stay at the level of decisions made before or at the start of building.

## Card schema

```
### <source-short>.<kebab-id>
- phase: one of scale-and-stakes | domain | what-working-means | data |
  boundaries | integration-failure | security | first-slice | other
- ask: ONE question, in plain words, that can be asked of any new project.
  Avoid the book's jargon in the question itself; you may add the book's term
  in parentheses at the end.
- drives: the design decision the answer determines.
- branches: 2–4 lines of the form "if <answer> -> <consequence>", as the book
  supports them.
- skip when: when this question doesn't matter. Take it from the book if the
  author says so; otherwise write your own and append "[inferred]".
- story: OPTIONAL. A concrete failure or case from the book (1–2 sentences)
  showing what goes wrong when the question is skipped.
- source: Author, Short title, ch. N "<chapter title>", p. <page>
- evidence: a verbatim quote from that page, as short as the point allows
  (usually one sentence, at most a short paragraph), so the card can be
  checked against the book.
```

## Rules

1. **Only what the book says.** Every card must be supported by the cited
   pages. Do not import knowledge from other books or your own experience,
   except in fields marked [inferred].
2. **Page numbers.** Use the printed page number if you can see it in the
   extracted text, written `p. 123`. If you can only determine the PDF page
   index, write `pdf p. 123`. Never guess a page.
3. **Paraphrase.** Apart from the ≤20-word evidence quote, write everything in
   your own words. No code listings.
4. **Count.** 6–15 cards for your source, ranked by how much the answer would
   change the design of a typical new system. Fewer good cards beat many thin
   ones.
5. **Plain words.** Someone who has never read the book should understand each
   `ask` line.

## How to read the PDF

Use `pdftotext -f <first> -l <last> "<path>" -` (via Bash) to extract page
ranges; start with the table of contents (first ~20 pages) to find chapters.
You will not have time to read every page: read the chapters listed in your
task, using chapter introductions and summaries to decide where to read
closely. Don't read anything outside your assigned book.

## Output

Write all cards to the output path given in your task, as one markdown file
starting with `# Cards — <book title>` and a one-line note of which chapters
you read. Then reply with only the number of cards written.
