---
name: write-chapter
description: Write the next chapter of a planned Japanese book, one scene at a time, with interlinear glosses, furigana and grammar patterns. Use when Arndt asks to write or continue a book.
argument-hint: "[series and book number, chapter]"
---
Chapter: $ARGUMENTS

If the book has no `scenes.json`, do `/plan-book` first.

For each scene in the chapter:
1. Run `python3 tools/world.py brief BOOK SCENE`. Write from that and the end of the scene before. Give away nothing it marks NOT TOLD YET.
2. Run `python3 tools/jp.py words BOOK` once per chapter. Build the scene from known words plus the few planned new ones. Bring back words listed under 8 meetings.
3. Write the Japanese first, as Japanese, then the English line. Do not translate an English draft. Follow `method/language-rules.md`, `method/prose.md` and part 2 of `method/METHOD.md`.
4. Add it to `book.txt` in the format of `method/book-format.md`, and every new word or form to `lexicon.tsv`.

After the last scene of the chapter:
5. Add the patterns, drills and notes.
6. Run `python3 tools/jp.py check BOOK`. Fix every PROBLEM. If the new-word count is far over 10, cut words rather than explain more. Then run `python3 tools/prose.py BOOK` and do the pass at the end of `method/prose.md`.
7. Have the `japanese-editor` agent read the chapter. Give it the output of `python3 tools/jp.py text BOOK --through N`. Fix what it finds, at most two attempts for each line.
8. Bring this chapter’s questions in `gets.json` up to date, then run `/test-story` for this chapter.
9. Update `world/`: new facts, who learned what, threads planted or paid. Run `python3 tools/world.py check`.
10. Look at the remaining scenes. If this chapter changed what should follow, change the plan first.
11. Run `python3 tools/jp.py build BOOK` and tell Arndt where `index.html` is, with one line on anything you are unsure of.
