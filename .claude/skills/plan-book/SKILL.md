---
name: plan-book
description: Plan one book scene by scene before any text is written - events, who knows what, plants and payoffs, the emotion track, and the words and grammar it teaches. Use before drafting a new book.
argument-hint: "[series and book number]"
---
Book: $ARGUMENTS

1. Read the series' `plan.md`, `method/METHOD.md` parts 1 and 2, `method/language-rules.md` and `method/database.md`. If the book relives earlier days, read those chapters with `python3 tools/jp.py text BOOK`.
2. Make the folder `series/NAME/books/NN-short-name/` with `book.json`. Run `python3 tools/jp.py words` on it to see which words and patterns the reader has, and which words need more meetings.
3. Give Arndt the premise and the turn in a few sentences, with one alternative that differs in what happens. Go on with their choice.
4. Write `scenes.json`. Fill in every field. Check each scene: what is different at the end that cannot be undone? If nothing, cut it or merge it.
5. Compare each scene with the one before last, as in “link and shift” in `method/prose.md`. Read the target numbers in a row. Avoid long runs in one direction. The major setback and the climax come late.
6. Give each chapter its few new words and its one or two patterns, and put that list in the plan as `teaches` on the chapter's first scene. The words must be ones the scene truly needs.
7. For a very simple book, write the double meaning down: what each chapter seems to say, and what it says the second time. Add these to `world/threads.json`.
8. Add new people, facts and things to `world/`, and list them under `uses` in `book.json`. Run `python3 tools/world.py check` and fix every PROBLEM.
9. Write `gets.json`, as in step 1 of `/test-story`: what readers must understand by the end of each chapter, and what they must not be sure of yet. If something can only be understood from the introduction, put it in the story.
10. Show Arndt a short chapter list, then stop for their view before drafting.
