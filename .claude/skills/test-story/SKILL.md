---
name: test-story
description: Test whether readers understand a story - what they must get, and what they must not know yet - with fresh readers who see only the text. Use after a chapter is written or changed, or when Arndt asks if a joke, clue or ending works.
argument-hint: "[series and book number, chapters]"
---
Test: $ARGUMENTS

`python3 tools/gets.py status BOOK` says what needs testing. It notices when a chapter or its questions have changed since the last test. Work until it passes.

1. **Questions first.** If a chapter has none in `BOOK/gets.json`, write one to three before anybody reads it, in the format at the top of `tools/gets.py`. Take them from each scene's `change`, `plants` and `never_say`. Every joke gets one. Keep them neutral: a question never says there is something to notice.
2. **Prepare.** `python3 tools/gets.py prepare BOOK DIR --from M --through N`, with DIR a temporary folder. Test only the chapters that need it. The files start with the earlier books the reader is assumed to know, and leave out the introduction on purpose: the story has to work without it.
3. **Read.** Give each file to two new `blind-reader` agents, one with the usual model and one with a smaller model, which stands in for a less careful reader. Run them at the same time. Never reuse a reader. Send only this, with the path filled in:
   > Open this one file, and no other: PATH. It holds a story so far, then questions. Read the story once, in order, as an ordinary reader. Do not give scores or a report. Answer each question under its [id]: what you honestly took from it, in one or two sentences ("I don't know" is a good answer), how sure you are from 0 to 100, and the line that made you think so. Do not hunt for hidden meanings. If you have a suspicion, say it is one.
4. **Mark strictly**, against `get` and `not_yet` as they were written before the reading. A right guess under 50% sure is `partly`. Never change the list to fit an answer. Save each reader's marks as a file and add it with `python3 tools/gets.py record BOOK FILE`. Use the reader names `careful AI` and `smaller AI`, or a person's name. Arndt's own answers count above any AI's.
5. **Fix the text**, not the question. If the careful reader misses something, it is a fault. If only the smaller one does, fix it when it matters to the plot, the ending or a joke. Otherwise add `"accepted": "why"` to the item and tell Arndt. Check that the person who speaks a new line could know it. Change one line, then test that chapter again with new readers. After two attempts, change the scene instead.
6. Tell Arndt in a few lines what was missed, what was fixed, what was accepted, and whether anything leaked.
