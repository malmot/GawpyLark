---
name: weave-world
description: Build or change the shared world behind all the series - the master timeline from 1945, the big hidden events and their answers, and the links between series. Use when Arndt talks about the timeline, hidden events, crossovers or how series connect.
argument-hint: "[what to add or change]"
---
Task: $ARGUMENTS

1. Read `method/weaving.md` and `method/database.md`. Run `python3 tools/world.py timeline` and `python3 tools/world.py links`.
2. If a new hidden event is wanted, first ask Arndt for a seed if they have not given one. Then list five unlikely candidates and say what each would let a series be about. Drop any that could happen in another country or decade. Let Arndt choose.
3. For each chosen event write, in this order: what truly happened, who caused it and why, what the public believes, who still knows, what trace is left that someone could find today, and which kind of series could uncover it. Every event names its causes.
4. Look up the real history around it. Keep real people out of invented wrongdoing. Mark true events `real` with a source.
5. Add it to `world/`. Each event connects to at most two others.
6. For a link between series, answer the four tests in `method/weaving.md` before adding it.
7. Run `python3 tools/world.py check` and fix every PROBLEM. Show Arndt the new part of the timeline in a few lines, and ask about anything that would be hard to change later.
