---
name: new-series
description: Design a new series of books in the shared world, with its own genre, city, cast, vocabulary and links to the others. Use when Arndt wants to start another series.
argument-hint: "[genre, place or idea]"
---
Idea: $ARGUMENTS

1. Read `method/weaving.md`, `method/METHOD.md` part 1 and `method/language-rules.md`. Run `python3 tools/world.py timeline`.
2. If the timeline has no event with a filled-in `truth` for this series to uncover, stop and do `/weave-world` first.
3. Offer Arndt three different directions, each in three sentences: the genre and city, the lead and what they want, and the hidden event it uncovers. Say which you would pick. Wait for the choice.
4. Decide the kind: `climb` (N5 to N2) or `steady` (one level). Decide what words it assumes. Name the field of vocabulary this series teaches that the others do not.
5. Plan it in layers from METHOD part 1, then the books: number, title, kind (main, parallel, backstory, interwoven), pages, words known, and one or two lines of story. Shape the whole as kishōtenketsu. Check that each book has its own turn.
6. Choose two or three things it shares with other series. For each, write what it means to a reader of both.
7. Write `series/NAME/plan.md` and `series.json`, using `series/only-the-words/` as the example. Add people, things, facts and threads to `world/`.
8. Run `python3 tools/world.py check` and `python3 tools/world.py links`. Fix every PROBLEM. Update "Where the work stands" in `CLAUDE.md`.
