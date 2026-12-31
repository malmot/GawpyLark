---
name: check-book
description: Check and revise a drafted book - scripts, a blind reader who has never seen the plan, a Japanese editor, then narrow fixes. Use when a book or several chapters are drafted, or when Arndt asks if something works.
argument-hint: "[series and book number]"
---
Book: $ARGUMENTS

1. Run `python3 tools/jp.py check BOOK` and `python3 tools/world.py check`. Fix every PROBLEM first. Run `python3 tools/prose.py BOOK` too, and decide for each line it lists whether the repetition is meant.
2. Run `python3 tools/jp.py text BOOK`. Give that output, and nothing else, to the `blind-reader` agent. Say how many scenes there are and where each begins, in neutral words. Never mention the plan, the genre, or what you hope it will notice.
3. Save its scores as `BOOK/reader.json` and run `python3 tools/compare.py BOOK/scenes.json BOOK/reader.json`. Then run `python3 tools/shape.py BOOK`, which also shows the shape of each chapter and of the whole book, and writes the chart `BOOK/shape.html`.
4. Compare its beliefs with the plan. Did it miss a reveal? Did it guess one early that depends on surprise? In a book with a double meaning, it should find the first meaning complete and notice nothing missing that spoils it.
5. Run `/test-story` for the whole book, until `python3 tools/gets.py status BOOK` passes.
6. If the whole book has not been through the `japanese-editor` agent, do that now.
7. List the faults: the exact words, what is wrong, the new words. Change only those. Two attempts at most, then change the plan instead.
8. Run the scripts again and `python3 tools/jp.py build BOOK`.
9. Tell Arndt: what was fixed, what still worries you, and one question that only they can answer. Ask where they got bored or stopped believing it. Put their answer under "What we have learned" in `method/METHOD.md`.
10. When Arndt says it is good, and `gets.py status` still passes after the last change, set `status` to `written` in `book.json`, mark its paid threads, and update `CLAUDE.md`.
