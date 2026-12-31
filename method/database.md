# The story database

Plain JSON files in `world/`. Each entry has a short id, such as `yuris-watch`, that never changes once used. Dates are `1997`, `1997-10` or `1997-10-04`. A spot in a book is `series-folder/book` or `series-folder/book/chapter`, such as `only-the-words/05/3`.

| File | Main fields |
| --- | --- |
| `events.json` | `date`, `what`, `people`, `because` (ids of earlier events). `root` for a first cause, `real` with a `source` for true history. A hidden event has `hidden`, `truth` and `public_version` |
| `people.json` | `name`, `known_as`, `born`, `died`, `want`, `secret`, `will_not` |
| `things.json` | Places and objects. `kind`, `name`, `note`, and for objects that travel, `history`: a list of `date` and `holder` |
| `facts.json` | Secrets and anything someone must not know too early. `text`, `known_by` (person and the story date they learn it), `reader_learns` (a spot, or null) |
| `threads.json` | Plants and payoffs. `plant`, `first_reading`, `second_reading`, `payoff`, `status`: planned, planted or paid |

## Each series: `series/NAME/`
`plan.md` is the plan in words. `series.json` has `title`, `kind` (climb or steady), `genre`, `city`, `level`, `events_uncovered`, `planned_books`, and:
- `assumes`: words the reader already has from elsewhere, such as `[{"series": "only-the-words", "through_book": 5}]`. Leave it empty for a series that starts from zero.
- `will_share`: links planned before any book is written, such as `{"things": ["yuris-watch"]}`.

## Each book: `series/NAME/books/02-short-name/`
| File | What it is |
| --- | --- |
| `book.json` | Title, narrator, status (planned, drafting, written), help settings, and `uses`: every person, thing and event from `world/` in the book |
| `scenes.json` | The scene plan, below |
| `book.txt` | The text. See `book-format.md` |
| `lexicon.tsv` | Only the words this book adds |
| `cover.svg` | Optional picture |
| `index.html` | The page to read, made by `jp.py build`. Never edit it by hand |

`help` takes `furigana`, `sounds` and `meanings`, each `all`, `new` (only words from this book) or `none`. Set `polite_taught` to true from the book that teaches polite form. `polite_narration` is for a narrator who really writes politely. `not_polite` lists dictionary words that only look polite, such as 覚ます. `note_readings` fixes furigana inside notes.

## A scene in `scenes.json`
```json
{"scenes": [{
  "chapter": 1, "date": "2026-04-07", "pace": "scene",
  "part": "ki",
  "job": "curiosity about whose tray it is",
  "sees_it": "mrs-mori", "cast": ["mrs-mori", "hale"], "things": ["school"],
  "wants": {"mrs-mori": "what each person wants from the others here"},
  "tries": "what they try, and why it fails or costs them",
  "change": "what is different at the end and cannot be undone",
  "facts": [], "plants": [], "payoffs": [],
  "never_say": "what nobody states outright",
  "target": [0, 2, 5],
  "target_because": "the event behind each number"
}]}
```
`target` is how things stand for the lead (-5 to 5), tension (0 to 10) and curiosity (0 to 10). `pace` is scene, summary, pause or ellipsis.

`world.py brief BOOK SCENE` turns this into the writer's sheet, and says for every secret who knows it on that date and whether the reader has been told.
