# Making the rules enforce themselves

Research and a proposal, 31 December 2026. **Nothing here is built yet**, apart from `tools/prose.py`, which reports and never blocks. `prose.md` says what good prose does. This file is about how a program can hold us to it when the AI has forgotten.

## What the evidence says
| Finding | What it means for us |
| --- | --- |
| Models correct themselves well with reliable outside feedback. A survey found no work showing that feedback from a prompted model alone does it, except in specially suited tasks ([Kamoi and others](https://arxiv.org/abs/2406.01297)) | A script gives the verdict, not the AI |
| A story generator for language learners has an ordinary program check every word, then regenerates. Its stories were more grammatical and coherent than those made by forcing words during generation ([SRS-Stories](https://arxiv.org/pdf/2512.18362); English, Polish, Chinese) | Write freely, check, repair. This is our `jp.py check`, extended to style |
| Prompting alone failed to keep Japanese at beginner level: 39% understood, against 83% with a control program steering each word ([Jin and others](https://arxiv.org/pdf/2506.04072)) | Instructions are not enough. Their method needs access to the model's insides, which we don't have with Claude |
| Asking for variety and raising randomness hardly helped stories differ ([D K and Hatzel](https://arxiv.org/pdf/2606.17350)). Making different specifications first, then writing from them, did help on five open-ended tasks ([Zhang and others](https://arxiv.org/pdf/2606.10302)) | Decide the variety outside the draft, before it |
| AI rewriting pulled 300 personal stories toward one polished style, even when told to keep the voice ([van Nuenen](https://arxiv.org/pdf/2604.22142)) | Repair only the lines that fail. Never “rewrite the chapter” |
| Forcing output through a grammar can distort what the model would have written ([Park and others](https://arxiv.org/abs/2405.21047)) | Don't generate sentences from a grammar |
| A Japanese phrase checker caught 60% of AI text loaded with typical habits, but 1 of 40 texts written normally ([ja-writing-guard](https://hermes-agent.nousresearch.com/docs/plugins/ja-writing-guard), its makers' own test) | Phrase lists catch clichés only. Passing never means “human” |

## Our own test
We ran the seven measures in `prose.py` over the 121 human passages.

| Rule | Human passages wrongly rejected |
| --- | --- |
| Fail on any one measure | 37% |
| Fail on two or more | 18% |
| Fail on three or more | 5% |

So one odd number should warn, and three should block. This is optimistic, because the limits came from the same 121 passages. Book 1 failed 7 and 5 (its two passages) before the edit of 31 December, and 4 and 3 after. Its sentences are a third as long as the human ones, so a beginner book needs limits of its own.

## Proposed design
1. **Deal the shapes before drafting.** A script reads the scene plan and the grammar taught so far, and deals each scene a mix: which sentences are short or long, what each opens with, how the chapter ends. It never deals the same kind of ending twice running. The AI writes to that, and may break it for a reason.
2. **Block on exact faults.** Three narration sentences in a row with the same opening or ending. A narration sentence repeated in the same chapter. A chapter ending like the one before. A listed stock phrase. Each message names the line.
3. **Check grammar order.** `jp.py check` tests words, but nothing tests whether a pattern is used before the chapter that teaches it. Our text is already split into words, so this needs a word-class column in the lexicon, not a parser.
4. **Never get worse.** Compare the numbers with our earlier books as well as with people.
5. **Exceptions are written down.** `book.json` lists each repetition that is meant, with the reason, so もう一度 three times can pass.

## What makes it impossible to forget
- **A Stop hook** in `.claude/settings.json`. Claude Code runs it whenever the AI tries to finish, and the AI is sent back if a book fails ([reference](https://code.claude.com/docs/en/hooks)). After eight blocks in a row with no tool call between them, it lets go. A hook on the Edit tool alone would miss changes made by a script.
- **The same check on GitHub**, for every push. It works whichever AI or person wrote the text.
- **Ask before the limits change.** Otherwise the easiest way to pass is to loosen the rule. Require permission to edit the checker, its limits and the exceptions.

## Considered and left out
- **textlint** and its [AI-writing rules](https://github.com/textlint-ja/textlint-rule-preset-ai-writing): the rules are aimed at articles (lists, bold, hype), and it needs Node.
- **Grammatical Framework**, which has a [Japanese grammar](https://github.com/GrammaticalFramework/gf-rgl/tree/master/src/japanese): it can produce correct sentences, not chosen ones. It could make drill lines one day.
- **A single “human-likeness” score.** Text can be tuned to a score and still be dull.

## What no program here can do
Say whether a sentence is natural, a scene is alive or a repetition is beautiful. The gate stops known faults. A native speaker and Arndt judge the rest.
