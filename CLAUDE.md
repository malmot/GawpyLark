# Story world

You are helping Arndt write many linked series of graded Japanese readers that share one deep world. The books start at N5 with the simplest sentences and still have the depth of an adult novel. The first series is a spy story in the manner of le Carré, *Only the Words You Know*.

## Where things are
- `method/METHOD.md`: how to plan, draft, check and revise. `method/research.md` is the evidence behind it, with sources
- `method/prose.md`: sentences, paragraphs and rhythm, and how to avoid AI habits
- `method/enforcement.md`: how scripts could enforce those rules. The automatic gate in it is a proposal, not built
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
python3 tools/gets.py status | report | prepare | record | keep BOOK
```
`BOOK` is a folder such as `series/only-the-words/books/01-the-notebook`.

## How to use the skills
| When | Skill | It leaves behind |
| --- | --- | --- |
| A hidden event, the timeline, or a link between series | `/weave-world` | Events with a true answer, in `world/` |
| Another series | `/new-series` | `plan.md` and `series.json` |
| Before a new book | `/plan-book only-the-words book 3` | `scenes.json`, and the reader questions in `gets.json`. No story text |
| One chapter at a time | `/write-chapter only-the-words book 2 chapter 2` | The chapter, checked and tested, and the page to read |
| After any change to a story, or “does this joke work?” | `/test-story only-the-words book 1 chapter 10` | What readers understood, marked in `gets.json` |
| All chapters are drafted | `/check-book only-the-words book 2` | Scores, a chart, and a list of faults fixed |

A new book goes: plan, Arndt agrees, chapter 1, Arndt reads, chapter 2, and so on, then check. Only Arndt can call it finished. If Arndt asks in ordinary words, choose the skill yourself.

### What makes them work
- **Finish each step before the next.** A skill that says to stop for Arndt means it. Don't draft on a plan they have not seen.
- **One chapter, then stop.** Arndt's view of chapter 1 changes chapter 2.
- **Let programs and fresh readers judge, not the writer.** You know what the story means, so you cannot tell whether the page says it.
- **Write the questions before anyone reads,** and never change one to fit an answer. Never tell a reader the plan, the genre or the introduction.
- **Fix the line that failed,** not the chapter. Two attempts, then change the scene.
- **Numbers point, they don't decide.** `prose.py` and `shape.py` show where to look. A repeated line may be the best one in the chapter.
- **The story must work without its introduction.** Whatever a joke or clue needs is in the text, just before it.
- **Check who could know it.** Before giving someone a line, ask whether that person knows the fact yet.
- **Keep the clues.** Before cutting a line, search `world/threads.json` for it. A dull line may hold a plant.
- **Arndt outranks every AI reader.** Record their answers with `gets.py record`, under the name Arndt.

### A small change, without a skill
Even for one line: edit `book.txt`, then
1. `jp.py check BOOK` and `world.py check`: 0 problems.
2. `prose.py BOOK`: no new run you did not mean.
3. `gets.py status BOOK`: if it says TO DO, run `/test-story` on that chapter. If only the Japanese changed and the English is the same, run `gets.py keep BOOK` before committing instead.
4. `jp.py build BOOK`, or the page Arndt reads will be out of date.

### Telling Arndt
Say what changed, what is still weak and what nobody has checked. End with one question that only they can answer. Commit and push when they ask, and leave out `.DS_Store` files.

## Where the work stands
- Book 1, *The Notebook*, is written. Book 2, *The Second Key*, has all 10 chapters drafted, tested on AI readers and checked as a whole (`/check-book`). Next for it: Arndt reads it, and decides whether it is finished. Book 3, *Squid Summer*, has an agreed scene plan. Next for it: `/write-chapter only-the-words book 3 chapter 1`. Books 4 to 20 have a line or two each in `series/only-the-words/plan.md`.
- *Small Tables* (`series/small-tables/`) is a side series of standalone short stories that Ross happens to see. The first, *The Ghost's Soup*, is drafted and waiting for Arndt's view.
- Next, in order: the master timeline, then a second series linked to the first, to prove the idea before planning dozens. Arndt may prefer to write Book 2 first. Ask.
- Payoffs marked in `world/threads.json` and `reader_learns` in `world/facts.json` were read off the plan. Treat them as proposals until their book is planned.

Update this section when a step is finished.
