# Language rules for the Japanese books

## Arndt's rules
- **Plain form first.** All narration is plain form. Polite form appears only when somebody speaks.
- **Don't rush polite form.** Joined sentences, reasons, conditionals and other harder structures are taught well before it.
- **Kanji with furigana**, from page one.
- **Start super simple, N5, and climb slowly.** One series goes from N5 to N2 over about 20 books, not one. The first books are short, about 20 pages. The last are hundreds of pages.
- **A few new words at a time**, laid out interlinear, with a simple grammar pattern section every so often.
- **The depth of a real adult novel**, even when the sentences are tiny. The model is le Carré. Early chapters take on a second meaning later.

## How we apply them
- **New words.** Aim for about 10 a chapter. Go higher only for names, numbers and dates. `jp.py check` prints the count.
- **Words come back.** Aim for at least 8 meetings for each word across the books, and more is better. Before writing, run `jp.py words` and bring back what is listed under 8.
- **Drills use only words the story has already shown.**
- **One pattern, or two, per chapter.** Each has a template, a plain-English line, two to four drill lines and a short note. The note says why, and points at something in the story when it can.
- **Nothing has to be looked up elsewhere.** The ? on each line explains every structure in it, even one the patterns have not reached. See `book-format.md`.
- **Help fades in a climbing series.** Sounds in Latin letters stop after Book 3. From Book 6 only new words have a meaning underneath. After Book 10 only words new to the series have furigana. Set this in each `book.json`.
- **Speech style shows closeness.** Who uses plain form to whom is a story fact. A switch to です can end a friendship.
- **The Japanese must say who is speaking.** A reader with the English hidden has to be able to follow every conversation. Use 「…」と [A]は 言う or 聞く, and [A]が when the voice is new or unexpected: a first line from somebody the scene has not mentioned, or somebody breaking in. Somebody already introduced or just spoken to usually takes は, and somebody carried over from the scene before may keep it. This is our convention, not a law of Japanese. Every other spoken line gets a name label in Japanese, such as ロス「…」. The page makes it from the name that starts the line's English, so the two always match. `jp.py check` fails if a spoken line has neither.
- **Natural before simple.** If a beginner sentence is something no Japanese person would say, change the scene until it is natural.

## Order of grammar in a climbing series
| Books | Taught |
| --- | --- |
| 1 | だ, の, 「…」と 言う and 聞く, ある and いる, plain verbs and ない, が (but), て, から (so), じゃない, たら, plain past |
| 2 to 3 | ている, たい, つもり, と and ば conditionals, けど, のに, とき |
| 4 to 5 | Clauses that describe a noun, と思う, reported speech with と言った, こと and の, ように |
| 6 to 7 | Giving and receiving, ようだ and らしい, passive, たら and なら compared |
| 8 | Polite and shop Japanese |
| 9 to 10 | Causative, ておく, てしまう, はず, わけ |
| 11 to 15 | Longer chained sentences, hedging, office respect language |
| 16 to 20 | Written style, dialect, formal documents |

A new climbing series can teach the same order through different scenes. A steady series stays at one level and teaches few or no new patterns.

## Limits
- The exam publishes no official word list, so N-levels are estimates. Say so.
- The scripts check spelling, furigana, order and politeness. They cannot tell whether a sentence is natural. **A native speaker has to read every book before it is published**, and none has read Book 1 yet.
