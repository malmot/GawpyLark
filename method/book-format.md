# The format of book.txt and lexicon.tsv

`series/only-the-words/books/01-the-notebook/` is a full example.

## book.txt
```
# これは 誰の 鍵ですか | Whose key is this?
森+さん+は 大家+さん+だ。 = Mrs Mori is the landlady.
--
「誰+の 鍵+です+か。」 = Ross: Whose key is it?
> 私+も 大家+です{am}。 = I am a landlady too.
@ [A] の [B] | A's B, or B of A
誰+の 部屋？ = Whose room is it?
! の hooks one noun to the next, owner first.
```
| Mark | Meaning |
| --- | --- |
| `#` | Chapter title, Japanese then English |
| `--` | A break between scenes |
| `<` | A line somebody in the story writes, set apart just before `>`. In Book 1 it is Ross's line in his notebook. Optional, one per chapter. Its label is `own_label` in `book.json` |
| `>` | The chapter's last line, set apart. In Book 1 it is the teacher's answer in red ink. Optional, one per chapter. Its label is `red_label` in `book.json` |
| `@` | A grammar pattern. The lines after it are its drills |
| `!` | The note under the pattern |
| `?` | Optional, under a line: an extra note for that line alone, shown first when the reader presses its ? button |

In a line, a **space** separates phrases, `+` joins a particle or ending to its word, and ` = ` comes before the English. Start the English of a bare spoken line with the speaker and a colon. The page turns that name into a label in front of the Japanese too, using the word in the lexicon with that meaning, or `speakers` in `series.json`. When the Japanese names the speaker, the English does too, with no colon: `「はい。」+とb リン+さん+は 言う。 = “Yes,” says Lin.` `{am}` gives a word a different meaning in this one place, with `_` for a space. Close every 「 on its own line.

## The ? on every line
Every line has a ? that explains its grammar. The explanations come from `tools/grammar.txt`, which all books share, and quote the words of the line. `jp.py check` fails if a particle or a changed ending in a line has no explanation. Add the new structure to `tools/grammar.txt`, hardest first, and read what it says on a real line. For something only one line does, write a `?` line under it.

## lexicon.tsv
One word per line, with **tabs** between: word, furigana, sound, meaning, dictionary form. Leave out the last when the word is its own dictionary form.
```
鍵	鍵[かぎ]	kagi	key
飲まない	飲[の]まない	nomanai	don't drink	飲む
```
- Every form that appears in the text needs its own line, pointing to its dictionary form. A new form does not count as a new word.
- Two words spelled alike get a small letter: `が` is the subject marker and `がb` is "but".
- Put words from earlier books in only the first book that uses them. The tools look back.
