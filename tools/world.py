"""world.py : the shared story database. Standard library only.

  python3 tools/world.py check              contradictions, broken references, loose threads, links between series
  python3 tools/world.py brief BOOK SCENE   everything the writer needs for one scene, and nothing else
  python3 tools/world.py find WORDS         search every record
  python3 tools/world.py timeline           all events in date order
  python3 tools/world.py links              what each pair of series shares

The records live in world/*.json. method/database.md explains every field.
"""
import itertools, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
KINDS = ('events', 'people', 'things', 'facts', 'threads')

def load(p):
    try: return json.loads(Path(p).read_text(encoding='utf-8-sig'))
    except json.JSONDecodeError as x: sys.exit(f'STOPPED {p}: broken JSON, {x}')

W = {k: load(ROOT / 'world' / f'{k}.json') for k in KINDS}
SERIES = {p.parent.name: load(p) for p in sorted((ROOT / 'series').glob('*/series.json'))}
def key(d): return '%s/%02d' % (d.parent.parent.name, int(re.match('[0-9]+', d.name)[0]))
BOOKS = {key(p.parent): (p.parent, load(p)) for p in sorted((ROOT / 'series').glob('*/books/[0-9]*/book.json'))}

def isdate(d): return bool(re.fullmatch(r'\d{4}(-\d\d(-\d\d)?)?', str(d)))
def before(a, b):
    """True only if a is certainly earlier than b, so 1997 is not before 1997-10."""
    n = min(len(a), len(b)); return a[:n] < b[:n]
def by_then(a, b): return not before(b, a)
def place(ref):
    """'only-the-words/05/3' -> ('only-the-words', 5, 3). The chapter is optional."""
    m = re.fullmatch(r'([a-z0-9-]+)/(\d+)(?:/(\d+))?', ref or '')
    return (m[1], int(m[2]), int(m[3] or 0)) if m else None

def check():
    bad, notes = [], []
    def ref(kind, i, where):
        if i not in W[kind]: bad.append(f'{where}: no such entry in {kind}.json: {i}')
    def spot(r, where):
        p = place(r)
        if not p or p[0] not in SERIES: bad.append(f'{where}: "{r}" should look like series-folder/book or series-folder/book/chapter')
    for i, x in W['people'].items():
        for f in ('born', 'died'):
            if x.get(f) and not isdate(x[f]): bad.append(f'person {i}: {f} is not a date: {x[f]}')
    for i, x in W['events'].items():
        if not isdate(x['date']): bad.append(f'event {i}: not a date: {x["date"]}'); continue
        for p in x.get('people', []):
            ref('people', p, f'event {i}'); q = W['people'].get(p, {})
            if q.get('born') and before(x['date'], q['born']): bad.append(f'event {i} ({x["date"]}): {p} is not born until {q["born"]}')
            if q.get('died') and before(q['died'], x['date']): bad.append(f'event {i} ({x["date"]}): {p} died in {q["died"]}')
        for c in x.get('because', []):
            ref('events', c, f'event {i}')
            if c in W['events'] and before(x['date'], W['events'][c]['date']): bad.append(f'event {i} happens before its own cause, {c}')
        if not x.get('because') and not x.get('real') and not x.get('root'): notes.append(f'event {i} has no cause')
        if x.get('hidden') and not x.get('truth'): bad.append(f'hidden event {i} has no answer yet: fill in "truth" before any book uses it')
    n = sum(bool(x.get('hidden')) for x in W['events'].values())
    if n > 12: notes.append(f'{n} hidden events. About ten is the plan: more spreads the world thin')
    for i, x in W['things'].items():
        last = ''
        for h in x.get('history', []):
            if not isdate(h['date']): bad.append(f'thing {i}: not a date: {h["date"]}'); continue
            if last and before(h['date'], last): bad.append(f'thing {i}: its history is out of order at {h["date"]}')
            last = h['date']
            if h.get('holder'): ref('people', h['holder'], f'thing {i}')
    for i, x in W['facts'].items():
        for p, d in x.get('known_by', {}).items():
            ref('people', p, f'fact {i}')
            if not isdate(d): bad.append(f'fact {i}: {p} learns it on "{d}", which is not a date')
        if x.get('reader_learns'): spot(x['reader_learns'], f'fact {i}')
        else: notes.append(f'fact {i}: no book chosen yet for telling the reader')
    for i, x in W['threads'].items():
        for f in ('plant', 'payoff'):
            if x.get(f): spot(x[f], f'thread {i}')
        a, b = place(x.get('plant')), place(x.get('payoff'))
        if a and b and a[0] == b[0] and b[1:] < a[1:] and b[2]: bad.append(f'thread {i} pays off before it is planted')
        if not b: notes.append(f'thread {i} is open: no payoff chosen')
        elif x.get('status') != 'paid' and BOOKS.get(f'{b[0]}/{b[1]:02}', (0, {}))[1].get('status') == 'written': bad.append(f'thread {i} should be paid in {x["payoff"]}, which is written, but is not marked paid')
    for k, (d, m) in BOOKS.items():
        for kind, ids in m.get('uses', {}).items():
            if kind not in W: bad.append(f'{k}: uses an unknown kind, {kind}'); continue
            for i in ids: ref(kind, i, k)
        if m.get('narrator'): ref('people', m['narrator'], k)
        if (d / 'scenes.json').exists():
            for n, s in enumerate(load(d / 'scenes.json')['scenes'], 1):
                w = f'{k} scene {n}'
                if not isdate(s.get('date', '')): bad.append(f'{w}: needs a story date')
                for kind, f in (('people', 'cast'), ('facts', 'facts'), ('things', 'things'), ('threads', 'plants'), ('threads', 'payoffs')):
                    for i in s.get(f, []): ref(kind, i, w)
                for p in s.get('cast', []):
                    q = W['people'].get(p, {})
                    if q.get('died') and isdate(s.get('date', '')) and before(q['died'], s['date']): bad.append(f'{w} ({s["date"]}): {p} died in {q["died"]}')
                t = s.get('target')
                if t and not (len(t) == 3 and -5 <= t[0] <= 5 and 0 <= t[1] <= 10 and 0 <= t[2] <= 10): bad.append(f'{w}: target is standing -5 to 5, tension 0 to 10, curiosity 0 to 10')
    for s, x in SERIES.items():
        for i in x.get('events_uncovered', []): ref('events', i, f'series {s}')
        k = len(x.get('events_uncovered', []))
        if not 1 <= k <= 2: notes.append(f'series {s} uncovers {k} hidden events. The plan is one or two')
    if len(SERIES) > 1:
        got = {s: set() for s in SERIES}
        for a, b, sh in shared():
            for s in (a, b): got[s] |= {x.split(' (')[0] for x in sh}
        for s, ids in got.items():
            if not ids: notes.append(f'series {s} is not linked to any other')
            elif len(ids) > 3: notes.append(f'series {s} shares {len(ids)} things with others. The plan is two or three')
    for x in notes: print('note   ', x)
    for x in bad: print('PROBLEM', x)
    print(f"\n{len(SERIES)} series, {len(BOOKS)} books started, " + ', '.join(f'{len(W[k])} {k}' for k in KINDS) + f'. {len(bad)} problems')
    return bool(bad)

def used(s):
    out = {('events', i) for i in SERIES[s].get('events_uncovered', [])}
    for k, (_, m) in BOOKS.items():
        if k.split('/')[0] == s: out |= {(kind, i) for kind, ids in m.get('uses', {}).items() for i in ids}
    return out | {(k, i) for k, ids in SERIES[s].get('will_share', {}).items() for i in ids}
def shared():
    for a, b in itertools.combinations(SERIES, 2):
        yield a, b, sorted(f'{i} ({k})' for k, i in used(a) & used(b))

def brief(book, n):
    book = Path(book).resolve(); scenes = load(book / 'scenes.json')['scenes']
    if not 1 <= n <= len(scenes): sys.exit(f'STOPPED the book has scenes 1 to {len(scenes)}')
    s = scenes[n - 1]
    here = (book.parent.parent.name, int(re.match(r'\d+', book.name)[0]), s.get('chapter', 0))
    print(f'SCENE {n}'); [print(f'  {k}: {json.dumps(v, ensure_ascii=False)}') for k, v in s.items()]
    print('\nPEOPLE')
    for p in s.get('cast', []): print(f'  {p}: {json.dumps(W["people"][p], ensure_ascii=False)}')
    print('\nTHINGS')
    for t in s.get('things', []): print(f'  {t}: {json.dumps(W["things"][t], ensure_ascii=False)}')
    print('\nFACTS IN PLAY')
    ids = [i for i, f in W['facts'].items() if i in s.get('facts', []) or any(p in f.get('known_by', {}) for p in s.get('cast', []))]
    for i in ids:
        f = W['facts'][i]; r = place(f.get('reader_learns'))
        kn = [p for p in s.get('cast', []) if p in f.get('known_by', {}) and by_then(f['known_by'][p], s['date'])]
        told = bool(r) and r[0] == here[0] and (r[1] < here[1] or (r[1] == here[1] and 0 < r[2] < here[2]))
        now = bool(r) and r[0] == here[0] and r[1] == here[1] and r[2] in (0, here[2])
        print(f'  {i}: {f["text"]}\n     knows it in this scene: {", ".join(kn) or "nobody"}. Reader: ' + ('already told' if told else 'may learn it here, if this scene is the place' if now else 'NOT TOLD YET, do not give it away'))
    print('\nPLANT HERE'); [print(f'  {i}: {json.dumps(W["threads"][i], ensure_ascii=False)}') for i in s.get('plants', [])]
    print('\nPAY OFF HERE'); [print(f'  {i}: {json.dumps(W["threads"][i], ensure_ascii=False)}') for i in s.get('payoffs', [])]
    if n > 1: print('\nBEFORE THIS, scene', n - 1, 'ended with:', scenes[n - 2].get('change', ''))

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    a = sys.argv[1:]
    if a == ['check']: sys.exit(check())
    elif len(a) == 3 and a[0] == 'brief': brief(a[1], int(a[2]))
    elif len(a) > 1 and a[0] == 'find':
        q = [x.lower() for x in a[1:]]
        for k in KINDS:
            for i, x in W[k].items():
                t = json.dumps(x, ensure_ascii=False)
                if all(y in (i + t).lower() for y in q): print(f'{k}/{i}: {t}')
    elif a == ['timeline']:
        for i, x in sorted(W['events'].items(), key=lambda p: p[1]['date']): print(f"{x['date']:10}  {'HIDDEN ' if x.get('hidden') else 'real   ' if x.get('real') else '       '} {i}: {x['what']}")
    elif a == ['links']:
        if len(SERIES) < 2: print('Only one series so far, so there is nothing to link yet.')
        for x, y, sh in shared(): print(f'{x} + {y}: {", ".join(sh) or "nothing shared"}')
    else: sys.exit(__doc__)
