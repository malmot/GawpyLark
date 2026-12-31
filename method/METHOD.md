# Story method

**Status: a working draft.** It combines published research (`research.md`) with our own guesses, and it has not been proven against Arndt's taste. When Arndt says what they liked or disliked, change this file and write down why at the bottom.

Run the stages in order. Each stage gets only its own short list of rules. The story database is the memory between stages.

## 1. Plan in layers
1. **Premise.** Ask Arndt for a seed only they would supply: an image, a place, a memory. List five unlikely directions, each one you would give under a 10% chance. Drop the first idea and any that would fit another setting.
2. **True events.** Write what really happened, in time order. Every event names its cause. Fix five turning points: opportunity, change of plans, point of no return, major setback, climax. Setback and climax come late.
3. **Attempts.** List the lead's likeliest ways out. Give each a concrete reason it fails.
4. **People.** For each: a want, what caused it, a secret, what they will not do. The lead wants something the reader may object to.
5. **Telling.** For each scene, note what the reader, and each person, knows. Mark each hidden fact with its plant and its payoff. Reveals get rarer and larger.
6. **Emotion track.** For each scene set three numbers: how things stand for the lead (-5 to 5), tension (0 to 10), curiosity (0 to 10). Tie each number to an event. A number with no event behind it means the plan is wrong.

**Kishōtenketsu.** Introduction, development, turn, conclusion. The turn is something from outside that changes how the first two parts look. It does not need a fight. Use it at every scale: the series, a book, and often a chapter. In a very simple book, the turn can be one ordinary object seen again.

## 2. Draft one scene at a time
Input: `world.py brief`, plus the end of the previous scene. Nothing else.
- Write to the scene's job, its change, and what each speaker wants and hides.
- Nobody states the theme. Nobody explains a reveal the reader can work out.
- Plain named emotion is allowed. At most one body sensation for emotion in a scene.
- Use names, figures and objects that belong only to this place.
- Prefer finite verbs to trailing "-ing" clauses. No tidy closing line on a scene.
- For the climax, write two versions that differ in what happens, not in wording.

After each scene, update the database: new facts, who learned what, plants paid. Then look at the remaining plan again.

## 3. Assess blind
A fresh reader gets the text only, never the plan (the `blind-reader` agent). `compare.py` sets the reader's curve against the planned one and flags gaps.

## 4. Revise narrowly
Fault, exact span, new span. Leave the rest alone. At most two attempts per fault, then change the plan instead.
`/test-story` checks what readers understood, against a list written before they read. `gets.py status` shows which chapters have changed since they were last tested.
A reader who misses the point of a reveal counts as a fault. A reader who guesses it early is a fault only if the scene depends on surprise.

Editing passes, one at a time, naming the exact span before any rewrite:
1. Structure: which passage could go with no loss?
2. Explanation: where does the text explain what is already clear?
3. Continuity: quote any two lines that conflict with each other or with the database.
4. Sentences: abstract nouns for actions, stock phrases, runs of same-shaped sentences. `prose.md` has the rules, and `tools/prose.py` finds the runs.

## 5. Judge
Side by side, order shuffled, one question at a time. AI preference is a hint. **Arndt's choice is the result.**

## What we have learned
(Date, what Arndt said, what changed.)

- **31 December 2026.** With the English hidden in Book 1, there was no way to know who was speaking: the names were only in the English. Speech tags (と 言う, と 聞く) now start in Book 1, chapter 1, and `jp.py check` looks for talk with no named speaker.
- **31 December 2026.** Book 1 was meant to be Ross's homework notebook from start to finish. Arndt missed that several times, and asked why anyone would write so much in one. Now Ross tells the story directly, and the notebook is an object in it: one written line a chapter, and one answer. The lesson: if a book depends on a frame, the story has to show it, not the introduction. A frame also has to explain how much gets written down.
- **31 December 2026.** Arndt missed the joke in Book 1, chapter 1, where three classmates take Ross for the teacher. It depended on his age, which only the introduction gave. The story now says he is 54, the mistake grows each time, and the real teacher gives it a punchline. The lesson: everything a joke needs must be in the story, just before the joke. Two AI readers had understood it, because they had read the introduction, so they did not warn us.
