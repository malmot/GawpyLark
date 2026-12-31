"""gets.py : did the reader get it? Standard library only. The /test-story skill runs the whole loop.

  python3 tools/gets.py prepare BOOK DIR [--from M] [--through N]   write one file for each fresh reader into DIR
  python3 tools/gets.py record  BOOK MARKS.json                     check a reader's marks and add them to gets.json
  python3 tools/gets.py report  BOOK                                the lists, and each kind of reader's latest marks
  python3 tools/gets.py keep    BOOK                                after a change to the Japanese only: keep the marks. Refuses
                                                                    a chapter whose English differs from the last commit
  python3 tools/gets.py status  BOOK                                what still has to be tested. Fails if anything does

A reader file holds the books the reader is assumed to have read, then chapters 1 to N and the questions on the last few.
No introduction and no answers.

BOOK/gets.json holds the lists. Each item has:
  id, chapter   the reader is asked once this chapter is read
  ask           a neutral question. It must not give away that there is something to notice
  get           what a reader should understand by now      (leave out if there is nothing)
  not_yet       what a reader must not be sure of yet      (leave out if there is nothing)

MARKS.json is {"reader": "careful AI" or "smaller AI" or a person, "marks": {id: [mark, "what they said"]}}.
A mark is yes, partly or no (for get), or leak (80% sure or more of a not_yet, which cancels the rest).
"""
import datetime, hashlib, json, re, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import jp
MARKS = ('yes', 'partly', 'no', 'leak')
NEEDED = ('careful AI', 'smaller AI')
GROUP = 4   # chapters asked about in one file, at most

def check_run(r, ids):
    if not r.get('reader') or not r.get('marks'): raise jp.Bad('a run needs reader and marks')
    for i, m in r['marks'].items():
        if i not in ids: raise jp.Bad(f'run by {r["reader"]}: no question is called {i}')
        if not (isinstance(m, list) and len(m) == 2 and m[0] in MARKS and m[1]): raise jp.Bad(f'run by {r["reader"]}, {i}: needs [{" or ".join(MARKS)}, "what they said"]')

def load(book):
    d, C = jp.jload(book / 'gets.json'), jp.parse(book / 'book.txt'); seen = set()
    for x in d['items']:
        w = f'gets.json item {x.get("id")}'
        if not all(x.get(k) for k in ('id', 'chapter', 'ask')): raise jp.Bad(f'{w}: needs id, chapter and ask')
        if x['id'] in seen: raise jp.Bad(f'{w}: is listed twice')
        if not (x.get('get') or x.get('not_yet')): raise jp.Bad(f'{w}: needs get or not_yet')
        seen.add(x['id'])
    for r in d.setdefault('runs', []): check_run(r, seen)
    return d, C

def save(book, d):
    j = lambda x: json.dumps(x, ensure_ascii=False)
    run = lambda r: '  {' + ', '.join(f'{j(k)}: {j(v)}' for k, v in r.items() if k != 'marks') + ', "marks": {\n' + ',\n'.join(f'   {j(k)}: {j(v)}' for k, v in r['marks'].items()) + '}}'
    (book / 'gets.json').write_text('{\n "items": [\n' + ',\n'.join('  ' + j(x) for x in d['items']) + '\n ],\n "runs": [\n' + ',\n'.join(map(run, d['runs'])) + '\n ]\n}\n', encoding='utf-8')

def chapter_text(c, m):
    out = [f"== {c['e']} =="]
    for r in c['story'] + [c[k] for k in ('own', 'red') if c[k]]:
        if r is None: out.append(''); continue
        t = ''.join(a + re.sub('[a-z]+$', '', w).replace('_', '') + z for g in r[0] for a, w, _, z in g)
        label = m.get('own_label', 'Written') if r is c['own'] else m.get('red_label', 'In red') if r is c['red'] else ''
        out.append((f'({label}) ' if label else '') + t + '  = ' + r[1])
    return '\n'.join(out)

def prints(book, d, C):
    """A fingerprint of each chapter: its text and its questions. When it changes, the chapter needs a new test."""
    m = jp.jload(book / 'book.json')
    return {str(i): hashlib.sha256((chapter_text(c, m) + ''.join(x['ask'] + x.get('get', '') + x.get('not_yet', '') for x in d['items'] if x['chapter'] == i)).encode()).hexdigest()[:10] for i, c in enumerate(C, 1)}

def whole(book, C): m = jp.jload(book / 'book.json'); return f"# {m['title']}\n\n" + '\n\n'.join(f'Chapter {i}\n' + chapter_text(c, m) for i, c in enumerate(C, 1))

def prepare(book, out, start, through):
    d, C = load(book); before = ''.join(whole(b, jp.parse(b / 'book.txt')) + '\n\n\n' for b in jp.earlier(book)); through = through or len(C)
    if not 1 <= start <= through <= len(C): raise jp.Bad(f'the book has chapters 1 to {len(C)}')
    n = through - start + 1; k = -(-n // GROUP); out.mkdir(parents=True, exist_ok=True); a = start
    for g in range(k):
        b = a + (n - (a - start)) // (k - g) - 1; Q = [x for x in d['items'] if a <= x['chapter'] <= b]
        if Q:
            f = out / f'reader-{a}-to-{b}.txt'
            f.write_text(before + whole(book, C[:b]) + f"\n\n== Questions about {jp.jload(book / 'book.json')['title']} ==\n" + '\n'.join(f"{i}. [{x['id']}] (chapter {x['chapter']}) {x['ask']}" for i, x in enumerate(Q, 1)) + '\n', encoding='utf-8')
            print(f'{f}   {len(Q)} questions')
        else: print(f'chapters {a} to {b} have no questions in gets.json')
        a = b + 1

def record(book, f):
    d, C = load(book); r = jp.jload(f); check_run(r, {x['id'] for x in d['items']}); P = prints(book, d, C)
    of = {x['id']: str(x['chapter']) for x in d['items']}
    d['runs'].append(dict(date=str(datetime.date.today()), reader=r['reader'], text={c: P[c] for c in sorted({of[i] for i in r['marks']}, key=int)}, marks=r['marks']))
    save(book, d); print(f"added {len(r['marks'])} marks by {r['reader']}")

def keep(book):
    """The marks still count if a chapter means the same. The last commit is what they are compared with."""
    d, C = load(book); new = prints(book, d, C)
    git = subprocess.run(['git', 'show', 'HEAD:./book.txt'], cwd=book, capture_output=True)
    if git.returncode: raise jp.Bad('there is no committed book.txt to compare with')
    with tempfile.TemporaryDirectory() as t:
        f = Path(t) / 'book.txt'; f.write_bytes(git.stdout); O = jp.parse(f)
    old = prints(book, d, O); english = lambda c: [r and r[1] for r in c['story'] + [c['own'], c['red']]]
    for i, (a, b) in enumerate(zip(O, C), 1):
        c = str(i)
        if old[c] == new[c]: continue
        if english(a) != english(b): print(f'  chapter {c}: the English changed too, so it needs a new test'); continue
        hit = [r for r in d['runs'] if old[c] in (r.get('text', {}).get(c), r.get('kept', {}).get(c))]   # kept: the committed version the marks were carried over from
        for r in hit: r['text'][c] = new[c]; r.setdefault('kept', {})[c] = old[c]
        print(f'  chapter {c}: ' + ('marks kept' if hit else 'had no marks to keep'))
    save(book, d)

def latest(d):
    """{(reader, question): (mark, what they said, fingerprint of the chapter they read)}, the newest of each."""
    of = {x['id']: str(x['chapter']) for x in d['items']}
    return {(r['reader'], i): (*m, r.get('text', {}).get(of[i])) for r in d['runs'] for i, m in r['marks'].items()}

def report(book):
    d, C = load(book); L = latest(d); P = prints(book, d, C); who = list(dict.fromkeys(r['reader'] for r in d['runs']))
    print(f"{book.name}: {len(d['items'])} questions")
    for x in d['items']:
        got = [(w, *L[w, x['id']]) for w in who if (w, x['id']) in L]
        print(f"\nchapter {x['chapter']}: {x['ask']}" + ('   <-- LOOK' if any(g[1] in ('no', 'leak') for g in got) else ''))
        if x.get('get'): print('  should get:', x['get'])
        if x.get('not_yet'): print('  not yet:   ', x['not_yet'])
        for w, m, said, h in got: print(f'    {m:6} {w}: {said}' + ('' if h == P[str(x['chapter'])] else '   (the chapter has changed since)'))
    print()
    for w in who:
        al = [v[0] for (a, _), v in L.items() if a == w]; print(f'{w}: ' + ', '.join(f'{al.count(k)} {k}' for k in MARKS))

def status(book):
    if not (book / 'gets.json').exists(): print(f'{book.name}: TO DO write gets.json, the questions'); return 1
    d, C = load(book); L = latest(d); P = prints(book, d, C); todo = 0
    for i in range(1, len(C) + 1):
        Q = [x for x in d['items'] if x['chapter'] == i]; say = []
        if not Q: say.append('has no questions')
        for w in NEEDED:
            old = [x['id'] for x in Q if L.get((w, x['id']), (0, 0, 0))[2] != P[str(i)]]
            if old: say.append(f'{w} has not read it as it is now')
        for x in Q:
            for (w, q), v in L.items():
                if q == x['id'] and v[0] in ('no', 'leak') and v[2] == P[str(i)] and not x.get('accepted'): say.append(f'{w}: {v[0]} on [{q}]')
        if say: todo += 1; print(f'  TO DO chapter {i}: ' + '; '.join(say))
    print(f'{book.name}: ' + (f'{todo} of {len(C)} chapters need work' if todo else f'all {len(C)} chapters tested as they are now')); return bool(todo)

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); a = sys.argv[1:]
    num = lambda f, d=None: int(a[a.index(f) + 1]) if f in a else d
    if len(a) < 2 or a[0] not in ('prepare', 'record', 'report', 'keep', 'status') or (a[0] in ('prepare', 'record') and len(a) < 3): sys.exit(__doc__)
    try:
        book = Path(a[1]).resolve()
        if a[0] == 'prepare': prepare(book, Path(a[2]), num('--from', 1), num('--through'))
        elif a[0] == 'record': record(book, a[2])
        elif a[0] == 'report': report(book)
        elif a[0] == 'keep': keep(book)
        else: sys.exit(status(book))
    except (jp.Bad, FileNotFoundError, json.JSONDecodeError) as x: sys.exit(f'STOPPED {x}')
