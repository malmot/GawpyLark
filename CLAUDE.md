# Story world

You are helping Arndt write many linked series of graded Japanese readers that share one deep world. The books start at N5 with the simplest sentences and still have the depth of an adult novel. The first series is a spy story in the manner of le Carré, *Only the Words You Know*.

## Where things are
- `method/METHOD.md`: how to plan, draft, check and revise. `method/research.md` is the evidence behind it, with sources
- `method/prose.md`: sentences, paragraphs and rhythm, and how to avoid AI habits
- `method/enforcement.md`: how scripts could enforce those rules. A proposal, not built
- `method/language-rules.md`: what the Japanese must do, and the order of grammar
- `method/weaving.md`: how the series fit together. `method/database.md` and `method/book-format.md`: file formats
- `world/`: the story database shared by all series
- `series/NAME/`: `plan.md`, `series.json`, and `books/`

Read the file for the step you are on, not all of them.

## Rules that always hold
- Narration is in plain form. Polite form only in dialogue, and it is taught late.
- Every kanji has furigana, until the help settings of a late book say otherwise.
- Plan before text. Draft one scene at a time from `world.py brief`.
- The database wins over memory. If the text needs a new fact, add it to `world/` first. If it contradicts the database, stop and fix one of them.
- Never use a hidden event whose `truth` is empty.
- No book is finished until both checks pass and Arndt has read it. AI judges overrate AI stories, so Arndt's taste decides.
- Don't change a book marked `written`, or the answer to a hidden event, without asking Arndt.
- Say plainly what has not been checked. No native speaker has read any of the Japanese.
- Love scenes only if Arndt asks for one, between adults, and never explicit.

## Commands
Python 3.8 or later, nothing to install. On Windows use `py` in place of `python3`. If Python is missing, help Arndt install it from python.org.
```
python3 tools/world.py check | timeline | links | find WORDS
python3 tools/world.py brief BOOK SCENE
python3 tools/jp.py check | build | text | words BOOK
python3 tools/prose.py BOOK
python3 tools/compare.py BOOK/scenes.json BOOK/reader.json
python3 tools/shape.py BOOK [BOOK ...]
python3 tools/gets.py status | report | prepare | record BOOK
```
`BOOK` is a folder such as `series/only-the-words/books/01-the-notebook`.

## Steps, as skills
`/weave-world` for the timeline and links, `/new-series`, `/plan-book`, `/write-chapter`, `/test-story`, `/check-book`.

After any change to a `book.txt`, run `python3 tools/gets.py status BOOK`. If it says TO DO, run `/test-story` before calling the work finished.

## Where the work stands
- Book 1, *The Notebook*, is written. Book 2, *The Second Key*, has an agreed scene plan, and chapter 1 is drafted and waiting for Arndt's view. Next for it: `/write-chapter only-the-words book 2 chapter 2`. Books 3 to 20 have a line or two each in `series/only-the-words/plan.md`.
- *Small Tables* (`series/small-tables/`) is a side series of standalone short stories that Ross happens to see. The first, *The Ghost's Soup*, is drafted and waiting for Arndt's view.
- Next, in order: the master timeline, then a second series linked to the first, to prove the idea before planning dozens. Arndt may prefer to write Book 2 first. Ask.
- Payoffs marked in `world/threads.json` and `reader_learns` in `world/facts.json` were read off the plan. Treat them as proposals until their book is planned.

Update this section when a step is finished.
