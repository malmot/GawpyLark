# Sentences, paragraphs and rhythm

`METHOD.md` covers what happens in a story. This file covers how it is written. The evidence was read on 31 December 2026. **Tested** means a study measured it. **Craft** means a rule of ours that no source here has tested.

## The main idea: repeat words, vary shapes
Learners need the same words many times. They do not need the same sentence many times. When a chapter feels mechanical, keep the vocabulary and change the shape: the length, the opening, the ending, or who the sentence is about.

`python3 tools/prose.py BOOK` counts these habits and compares them with 35 plain-form Japanese stories from Aozora Bunko (121 passages of 40 sentences). It prints the lines to look at. It is a pointer, not a judge.

## What goes wrong when AI writes fiction
| Habit | Evidence |
| --- | --- |
| Sentences all the same length | Tested in Japanese: the strongest single sign of AI in short stories, out of 18 measures, with a large effect ([ANLP 2026](https://www.anlp.jp/proceedings/annual_meeting/2026/pdf_dir/P9-11.pdf)) |
| Neighbouring sentences that do not follow from each other | Same study: AI stories were less connected from one sentence to the next |
| Descriptions that are all equally safe | Same study: people mix expected and surprising pairs of words. AI stays in the middle |
| Stock phrases | Tested in English: in one model, some three-word phrases were over 500 times commoner than in human writing. Voices barely above a whisper, hearts hammering, thick air, long shadows ([Antislop](https://arxiv.org/pdf/2510.15061)) |
| “It's not X, it's Y” | Same study: up to 6.3 times the human rate |
| Atmosphere before action | Tested in English and German: in opening lines the human rate of mood-setting was about 0.19, and GPT 4.1's about 0.47. People build a place by having somebody use it ([Rohrbacher and others](https://arxiv.org/pdf/2609.02482)) |
| The same story again | Tested: 88% of 20,000 AI stories used at least one of the same 11 words. Lighthouses, keepers, clockmakers, Elias, Mara, Elara ([Hamilton and Mimno](https://aclanthology.org/2026.emnlp-main.2013.pdf)) |

## Sentences
| Rule | How to check | From |
| --- | --- | --- |
| **Mix lengths.** Put a very short sentence beside a long one, at the moment that matters | `prose.py`: spread and jump | Book 1. Join with て, から and が |
| **Change the opening.** No more than two sentences in a row start with the same person or thing | `prose.py`: runs of openings | Book 1. Open with a time, a place or an object |
| **Drop 私は.** Once the reader knows who acts, leave the subject out. Human first-person narrators named themselves in about 17% of sentences, and most in 7% to 32% (18 stories, our count) | `prose.py`: narrator named | Book 1, a little. Freely from Book 3 |
| **Change the ending.** Break a run of だ, ある or た with a question, a noun on its own, or a line of speech. Later: のだ, だろう, ようだ, てしまう | `prose.py`: runs of endings | Book 1, then more with each new pattern |
| **Finish on the word that matters.** Japanese puts the verb last, so choose which verb | By eye | Book 1. Craft |
| **Spend strangeness once.** Striking sound and unexpected meaning moved readers. Odd grammar alone did not reliably ([Miall and Kuiken](https://sites.ualberta.ca/~dmiall/Cognitive/Readings/Miall%20Kuiken%20Foregrounding.pdf)) | At most one marked line a scene | Book 2 |

### た and る: the best tool Japanese gives us
In third-person narration, た tells it from outside, as fact. る moves inside a character, as something seen or felt now ([Trowell](https://jll.pitt.edu/ojs/JLL/article/view/190)). Novels switch between them within a paragraph. English cannot do this so clearly.
- Tell events in た. Switch to る for what the character notices, and return to た when they act.
- Every switch needs a reason. A random mix is worse than none.
- From Book 3, plan the switch in `scenes.json` as part of the scene's change. The study is of one third-person novella, so its use in first person is our extension.

## Paragraphs
In 19 Victorian novels, 75% of the paragraphs studied mixed two to four topics. A single-topic paragraph is rare, at most about 4%. The usual mix is something inside a person, something outside them, and an event that joins the two ([Stanford Literary Lab](https://litlab.stanford.edu/LiteraryLabPamphlet10.pdf)).
- **Combine, don't list.** A paragraph puts a feeling, an object or place, and an action together, and something is different at the end.
- **Break on a change** of person or place, on a step from cause to effect, or to widen the view.
- **Vary the size.** A one-line paragraph is an event. Save it.
- **No summing up.** Cut a last sentence that says what the paragraph meant.
- In Books 1 to 4 a group of lines between `--` does this job. Real paragraphs start when the page format allows, about Book 6.

## Moving on: link and shift
Japanese linked verse has working rules against repetition. Each verse joins the one before it, and must **not** go back to the one before that ([Carley's guide](https://www.ahapoetry.com/Bare%20Bones/RBless11.html)). A repeated image has to wait its turn ([renga](https://en.wikipedia.org/wiki/Renga)). Using this for prose is our idea.
- Each scene takes one thing from the last scene, and changes at least two of: place, time of day, company, mood, pace.
- Compare each scene with the one **before last**. If they feel alike, change one.
- An image that returns has to mean something new. The squid may come back. The squid meaning the same thing may not.

## Openings and endings
- Open with somebody doing something. Mood comes through what they touch.
- In one experiment, a story felt closed when it was complete and its questions were answered ([Klauk, Köppe and Weskott](https://www.diegesis.uni-wuppertal.de/index.php/diegesis/article/download/215/306)). So choose: answer the chapter's question and open a larger one, or leave it open on purpose.
- Rotate the kind of last line: an action, a spoken line, an object, a fact, a question. Not the same kind twice running. A refrain is allowed if the plan says why, and if it changes at least once.

## Voices
Fiction in Japanese marks people by pronoun, particle and ending, often in fixed types ([role language](https://en.wikipedia.org/wiki/Yakuwarigo)). Give each person two or three habits of their own in `people.json`, and avoid the stock type. Test: hide the speech tags and see whether a reader can tell who is talking.

## Stock phrases to avoid in Japanese
Our own list, not yet measured. Add to it whenever Arndt winces: 静寂が包む, 息を呑む, 胸が締め付けられる, 小さく頷く, どこか寂しげな, まるで〜かのように more than once a chapter, 〜ではなく〜だった as a flourish.

A ban alone is not a fix. In the Antislop tests, simply blocking thousands of listed words wrecked the writing, as scored by an AI judge. Go back to what the person does or wants, and write that.

## When repetition is right
Keep it when it is a drill, a joke, a ritual, or an echo that has changed meaning. もう一度 three times in Book 1, chapter 7 is right. Four sentences that begin おじいさんは because nobody looked is wrong.

## The pass, after each chapter
1. Run `prose.py`. For each run it lists, write “meant” and why, or fix it.
2. Change shape first: join two sentences, drop a subject, open with a place or an object. Add no new words for this.
3. Read the last lines of all the chapters together, then the first lines.
4. Read it aloud, or have it read. Stop where the voice goes flat.
Stop after two rounds. Pushing the numbers into range is not the goal.

## How far to trust this
- The human stories are mostly from before 1950, and their sentences are about three times as long as ours. A beginner's book will always look more repetitive. Compare our books with each other over time.
- The Japanese AI study is a conference paper without peer review, compared older stories with 2024–25 models, and does not show that readers mind.
- Studies of “fractal” sentence rhythm exist, but [a 2025 paper](https://arxiv.org/pdf/2508.19782) found the same pattern in random text. We do not use them.
- The closure study was read only in summary, and the linked-verse rules come from guides, not scholarship.
- We found no good study of comma rhythm, noun endings or sound-words in Japanese fiction.
