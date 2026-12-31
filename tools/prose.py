"""prose.py : how repetitive is the Japanese? Compared with human short stories. Standard library only.

  python3 tools/prose.py BOOK [BOOK ...]     measure each book, and list the exact lines to look at
  python3 tools/prose.py --baseline DIR      measure plain-text stories (*.txt) and print the human range

It counts habits. It cannot tell good from bad: a repeated line may be the best thing in the chapter.
method/prose.md says what each number means and when to ignore it.
"""
import json, re, sys
from pathlib import Path
from statistics import mean, pstdev, median
sys.path.insert(0, str(Path(__file__).resolve().parent))

WINDOW = 40   # narration sentences. Every measure is taken per window, so long and short texts compare fairly
NAMES = {
    'length':  'average sentence length, in characters',
    'spread':  'spread of sentence lengths (0 = all the same)',
    'jump':    'change of length from one sentence to the next',
    'ending':  'neighbouring sentences with the same ending',
    'opening': 'neighbouring sentences with the same opening',
    'endrun':  'longest run of one ending',
    'openrun': 'longest run of one opening',
    'echo':    'sentences that repeat an earlier one word for word',
}
LOW_IS_BAD = ('spread', 'jump')

def bare(s): return re.sub(r'[\s。、！？…「」『』（）―—・]', '', s)
def ending(s):
    s = bare(s)
    return s[-2:]
def opening(s):
    """The topic or first phrase: up to the first は, が, も, に or comma."""
    s = re.sub(r'^[\s　]+', '', s)
    m = re.match(r'(.{1,8}?)(?:は|が|も|に|、)', s)
    return m[1] if m else bare(s)[:3]
def run(xs):
    best = n = 1
    for a, b in zip(xs, xs[1:]):
        n = n + 1 if a == b else 1; best = max(best, n)
    return best
def same(xs): return mean(a == b for a, b in zip(xs, xs[1:]))

def measure(S):
    L = [len(bare(s)) for s in S]; E = [ending(s) for s in S]; O = [opening(s) for s in S]; B = [bare(s) for s in S]
    m = mean(L)
    return dict(length=m, spread=pstdev(L) / m, jump=mean(abs(a - b) for a, b in zip(L, L[1:])) / m,
                ending=same(E), opening=same(O), endrun=run(E), openrun=run(O), echo=1 - len(set(B)) / len(B))

def windows(S):
    if len(S) < WINDOW: return [S] if len(S) >= 15 else []
    return [S[i:i + WINDOW] for i in range(0, len(S) - WINDOW + 1, WINDOW)]

def narration_of_text(t):
    """Sentences outside quotation marks. A sentence that contains speech is left out."""
    t = re.sub(r'「[^」]*」[^。\n]*。?', '\n', t)
    return [s for s in (x.strip(' 　') for x in re.split(r'(?<=[。！？])|\n', t)) if len(bare(s)) > 1]

def book_lines(book):
    import jp
    out = []
    for n, c in enumerate(jp.parse(Path(book) / 'book.txt'), 1):
        for r in c['story']:
            if r is None: continue
            s = ''.join(a + re.sub('[a-z]+$', '', w).replace('_', '') + z for g in r[0] for a, w, _, z in g)
            out.append((n, s, r[1]))
    return out

ME = '(私|わたし|僕|ぼく)'
def names_self(S): return mean(bool(re.search(ME + '(は|も|が)', s)) for s in S)

def quantile(xs, q): xs = sorted(xs); return xs[min(len(xs) - 1, int(q * len(xs)))]

def baseline(d):
    rows, used, me = [], 0, []
    for p in sorted(Path(d).glob('*.txt')):
        S = narration_of_text(p.read_text(encoding='utf-8'))
        # our narration is plain form, so stories told in です and ます are not a fair comparison
        if not S or mean(bool(re.search('(です|ます|ました|ません|でした|ましょう)$', bare(s))) for s in S) > .2: continue
        w = windows(S)
        if len(S) >= 30 and mean(bool(re.search(ME, s)) for s in S) > .12: me.append(names_self(S))
        used += bool(w); rows += [measure(x) for x in w]
    print(json.dumps({'stories': used, 'windows': len(rows), 'first_person_stories': len(me), 'self': [round(quantile(me, q), 3) for q in (.1, .5, .9)], 'range': {k: [round(quantile([r[k] for r in rows], q), 3) for q in (.1, .5, .9)] for k in NAMES}}, ensure_ascii=False, indent=1))

def report(book):
    full = json.loads((Path(__file__).parent / 'prose_baseline.json').read_text(encoding='utf-8')); base = full['range']
    rows = book_lines(book); S = []
    for n, s, _ in rows:
        if '「' not in s: S += [(n, x) for x in re.split(r'(?<=[。！？])', s) if len(bare(x)) > 1]
    ws = windows([x for _, x in S])
    print(f'\n{Path(book).name}: {len(S)} sentences of narration')
    if not ws: print('  too short to measure'); return
    ms = [measure(w) for w in ws]
    for k, what in NAMES.items():
        v, (lo, mid, hi) = median(m[k] for m in ms), base[k]
        flag = '' if k == 'length' else '  <-- LOOK' if (v < lo if k in LOW_IS_BAD else v > hi) else ''
        print(f'  {what:52} {v:6.2f}   people {lo:.2f} to {hi:.2f}, middle {mid:.2f}{flag}')
    v = names_self([x for _, x in S]); lo, mid, hi = full['self']
    if v: print(f"  {'sentences where the narrator names themselves (私は)':52} {v:6.2f}   people {lo:.2f} to {hi:.2f}, middle {mid:.2f}{'  <-- LOOK' if v > hi else ''}")
    print('  Runs of three or more:')
    any_ = False
    for name, f in (('ending', ending), ('opening', opening)):
        i = 0
        while i < len(S):
            j = i
            while j + 1 < len(S) and S[j + 1][0] == S[i][0] and f(S[j + 1][1]) == f(S[i][1]): j += 1
            if j - i >= 2: any_ = True; print(f'    chapter {S[i][0]}, {j - i + 1} with the same {name} ({f(S[i][1])}): ' + ' '.join(x.strip() for _, x in S[i:j + 1]))
            i = j + 1
    if not any_: print('    none')
    import jp
    tags = [bare(s.rsplit('」', 1)[1]) for _, s, _ in rows if '」' in s and bare(s.rsplit('」', 1)[1])]
    if tags: print(f'  Speech tags: {len(tags)}, of {len(set(tags))} kinds. Most used: ' + ', '.join(f'{t} {tags.count(t)}' for t in sorted(set(tags), key=lambda t: -tags.count(t))[:3]))
    last = {}
    for n, s, en in rows: last[n] = (s, en)
    print('  How each chapter ends:'); [print(f'    {n}: {s}  ({en})') for n, (s, en) in last.items()]
    ends = [ending(s) for s, _ in last.values()]
    if run(ends) >= 3: print(f'    <-- LOOK: {run(ends)} chapters in a row end the same way')

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == '--baseline': baseline(a[1])
    elif a and not a[0].startswith('-'): [report(b) for b in a]
    else: sys.exit(__doc__)
