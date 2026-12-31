"""shape.py : the emotional shape of a book, scene by scene, chapter by chapter and as a whole. Standard library only.

  python3 tools/shape.py BOOK [BOOK ...]     print each book's shape and write BOOK/shape.html, the chart

It reads two files, and needs at least one of them:
  scenes.json   the plan: "target" on each scene
  reader.json   what readers felt: a list with one [standing, tension, curiosity, conflict] per scene,
                or {"readers": [list, list], "expected": {"chapters": [...]}} for several readers.
                Add "chapters", the chapter of each scene, to keep old scores readable after scenes are cut.
                A scene is a part between -- lines in book.txt, or one scene of scenes.json.

A shape describes a book. It does not say the book is good.
"""
import html, json, math, random, sys
from pathlib import Path
from statistics import mean
sys.path.insert(0, str(Path(__file__).resolve().parent))
import jp

M = ['standing', 'tension', 'curiosity', 'conflict']
WHAT = ['How things stand for the main person', 'Tension', 'Curiosity', 'Conflict']
RANGE = [(-5, 5), (0, 10), (0, 10), (0, 10)]
ARCS = {   # the six arcs of Reagan and others (2016), as simple curves of our own
    'steady rise': lambda t: t, 'steady fall': lambda t: -t,
    'fall, then rise': lambda t: -math.sin(math.pi * t), 'rise, then fall': lambda t: math.sin(math.pi * t),
    'rise, fall, rise': lambda t: math.sin(2 * math.pi * t) + t, 'fall, rise, fall': lambda t: -math.sin(2 * math.pi * t) - t}

def corr(a, b):
    ma, mb = mean(a), mean(b)
    d = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** .5
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / d if d else 0

def fit(v):
    """Arcs, best first, and how often shuffled scores fit some arc as well: near 0 is a real shape, over 0.1 may be chance."""
    n = len(v); T = {k: [f((i + .5) / n) for i in range(n)] for k, f in ARCS.items()}
    got = sorted(((corr(v, t), k) for k, t in T.items()), reverse=True)
    rnd, w, hit = random.Random(1), list(v), 0
    for _ in range(2000): rnd.shuffle(w); hit += max(corr(w, t) for t in T.values()) >= got[0][0]
    return got, hit / 2000

def load(book):
    """(chapter of each scene, readers, plan by scene, expected by chapter)"""
    plan = chapters = expected = None; readers = []
    p, r, b = book / 'scenes.json', book / 'reader.json', book / 'book.txt'
    if p.exists():
        s = jp.jload(p)['scenes']; chapters = [x['chapter'] for x in s]; plan = [x['target'] for x in s]
    if r.exists():
        d = jp.jload(r); readers = d['readers'] if isinstance(d, dict) else [d]
        expected = d.get('expected', {}).get('chapters') if isinstance(d, dict) else None
        n = len(readers[0])
        parts = [i for i, c in enumerate(jp.parse(b), 1) for _ in range(sum(x is None for x in c['story']) + 1)] if b.exists() else []
        if any(len(x) != n for x in readers): raise jp.Bad('the readers scored different numbers of scenes')
        if isinstance(d, dict) and d.get('chapters'):   # the scenes as they were when the readers read them
            if len(d['chapters']) != n: raise jp.Bad('reader.json: "chapters" needs one number for each scene')
            chapters, plan = d['chapters'], plan if plan and len(plan) == n else None
            if b.exists() and chapters != parts: print('  NOTE the scenes have changed since the readers read this')
        elif n == len(parts):
            if plan and n != len(plan): print('  the plan and the readers count scenes differently, so the plan is left out'); plan = None
            chapters = parts
        elif not chapters or n > len(chapters): raise jp.Bad(f'the readers scored {n} scenes. book.txt has {len(parts)}, the plan {len(chapters or [])}')
        for x in readers:
            for i, row in enumerate(x, 1):
                for v, (lo, hi) in zip(row, RANGE):
                    if not lo <= v <= hi: raise jp.Bad(f'reader.json scene {i}: {v} is outside {lo} to {hi}')
    if not chapters: raise jp.Bad(f'{book.name} has no scenes.json and no reader.json')
    return chapters, readers, plan, expected

def by_chapter(ch, v): return [mean(x for c, x in zip(ch, v) if c == k) for k in sorted(set(ch[:len(v)]))]

def report(book):
    print(f'\n{book.name}')
    ch, readers, plan, exp = load(book)
    main = [[mean(x[i][k] for x in readers) for i in range(len(readers[0]))] for k in range(len(readers[0][0]))] if readers else [list(c) for c in zip(*plan)]
    n = len(main[0]); C = [by_chapter(ch, v) for v in main]; names = sorted(set(ch[:n]))
    print(f"  {n} scenes, {len(names)} chapters. Scores from " + (f'{len(readers)} reader{"s" * (len(readers) > 1)}' if readers else 'the plan. Nobody has read it yet'))
    if len(readers) > 1:
        print('  Do the readers agree? (1 = same shape, 0 = none) ' + ', '.join(f'{M[k]} {corr([x[k] for x in readers[0]], [x[k] for x in readers[1]]):.2f}' for k in range(len(main))))
    best = None
    if len(names) >= 6:
        got, p = fit(C[0]); best = got[0][1] if p <= .1 else None   # a weak match is not a shape
        print(f'  Whole book: closest to "{got[0][1]}" ({got[0][0]:.2f}), then "{got[1][1]}" ({got[1][0]:.2f}).' + (f' Weak: shuffled scores do as well {p:.0%} of the time' if p > .1 else f' Shuffled scores do as well {p:.1%} of the time'))
    for k in range(1, len(main)):
        i = main[k].index(max(main[k])); print(f'  {M[k]:9} highest {main[k][i]:g} in scene {i + 1} of {n}, chapter {ch[i]} ({(i + 1) / n:.0%} through)')
    other, label = (exp, 'what we expected') if exp else ([list(x) for x in zip(*[by_chapter(ch, [t[k] for t in plan[:n]]) for k in range(3)])], 'the plan') if readers and plan else (None, '')
    if other:
        print(f'  Readers against {label}, by chapter: ' + ', '.join(f'{M[k]} {corr([x[k] for x in other], C[k]):.2f}' for k in range(min(len(other[0]), len(C)))))
    print('  Chapter by chapter: standing at the start and end, highest tension')
    for c in names:
        ix = [i for i in range(n) if ch[i] == c]; st = [main[0][i] for i in ix]; te = max(main[1][i] for i in ix)
        flat = all(max(v[i] for i in ix) - min(v[i] for i in ix) < 1 for v in main[:3]) and len(ix) > 1
        print(f'    {c:2}: {st[0]:+g} to {st[-1]:+g}, tension {te:g}' + ('   <-- LOOK: nothing moves' if flat else ''))
    i = 0
    while i < n:
        j = i
        while j + 1 < n and abs(main[1][j + 1] - main[1][i]) < 1: j += 1
        if j - i >= 5: print(f'  <-- LOOK: tension stays level for {j - i + 1} scenes, {i + 1} to {j + 1}')
        i = j + 1
    page(book, ch[:n], main, readers, plan[:n] if plan and readers else None, exp)
    return best

# ---------- the chart ----------
CSS = ''':root{color-scheme:light dark;--s:#fff;--p:#f9f9f9;--t:#191919;--u:#666;--g:#e7e7e7;--a:#c2c2c2;--c1:#257de0;--c2:#f47230}
@media(prefers-color-scheme:dark){:root{--s:#191919;--p:#0b0b0b;--t:#efefef;--u:#9c9c9c;--g:#303030;--a:#474747;--c1:#338ced;--c2:#e76624}}
body{font:15px/1.5 system-ui,sans-serif;background:var(--p);color:var(--t);margin:0;padding:24px}main{max-width:940px;margin:auto}
h1{font-size:22px;margin:0}p{color:var(--u);margin:4px 0 16px}figure{background:var(--s);margin:0 0 12px;padding:12px 16px}figcaption{font-weight:600}
svg{display:block;width:100%;height:auto;touch-action:pan-y}text{fill:var(--u);font-size:12px}.key span{margin-right:18px;color:var(--u)}.key i{display:inline-block;width:22px;border-top:2px solid var(--c1);vertical-align:middle;margin-right:6px}
.key .d{border-top:2px dashed var(--c2)}.key .b{border:0;height:10px;background:var(--c1);opacity:.18}#tip{position:fixed;pointer-events:none;background:var(--s);color:var(--t);border:1px solid var(--a);padding:6px 10px;font-size:13px;display:none;white-space:pre}
table{border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{padding:2px 12px 2px 0;text-align:right;border-bottom:1px solid var(--g)}.w{overflow-x:auto}'''
JS = '''const D=JSON.parse(document.getElementById('d').textContent),T=document.getElementById('tip');
document.querySelectorAll('svg').forEach(s=>{const h=s.querySelector('.h');s.onpointermove=e=>{const r=s.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*900;
const i=Math.max(0,Math.min(D.n-1,Math.round((x-34)/856*D.n-.5)));h.setAttribute('x1',34+(i+.5)*856/D.n);h.setAttribute('x2',34+(i+.5)*856/D.n);h.style.display='';
T.textContent=D.rows[i];T.style.display='block';T.style.left=Math.min(e.clientX+14,innerWidth-T.offsetWidth-8)+'px';T.style.top=Math.min(e.clientY+14,innerHeight-T.offsetHeight-8)+'px'};
s.onpointerleave=()=>{h.style.display='none';T.style.display='none'}})'''

def page(book, ch, main, readers, plan, exp):
    n = len(ch); X = lambda i: 34 + (i + .5) * 856 / n; H = 130
    title = jp.jload(book / 'book.json')['title']; figs = ''
    edges = [i for i in range(1, n) if ch[i] != ch[i - 1]]; spans = {c: [i for i in range(n) if ch[i] == c] for c in sorted(set(ch))}
    for k, v in enumerate(main):
        lo, hi = RANGE[k]; Y = lambda y: 8 + (hi - y) * H / (hi - lo)
        path = lambda pts: 'M' + 'L'.join(f'{x:.1f} {Y(y):.1f}' for x, y in pts)
        s = ''.join(f'<line x1=34 x2=890 y1={Y(y):.1f} y2={Y(y):.1f} stroke="var(--{"a" if y == 0 else "g"})"/><text x=26 y={Y(y) + 4:.1f} text-anchor=end>{y}</text>' for y in (lo, (lo + hi) // 2, hi))
        s += ''.join(f'<line x1={34 + i * 856 / n:.1f} x2={34 + i * 856 / n:.1f} y1=8 y2={8 + H} stroke="var(--g)"/>' for i in edges)
        s += ''.join(f'<text x={mean(X(i) for i in ix):.1f} y={H + 26} text-anchor=middle>{c}</text>' for c, ix in spans.items())
        if len(readers) > 1:
            up = [(X(i), max(r[i][k] for r in readers)) for i in range(n)]; dn = [(X(i), min(r[i][k] for r in readers)) for i in range(n)]
            s += f'<path d="{path(up + dn[::-1])}Z" fill="var(--c1)" opacity=.18 />'
        o = [(X(i), plan[i][k]) for i in range(n)] if plan and k < 3 else [(mean(X(i) for i in ix), exp[c - 1][k]) for c, ix in spans.items()] if exp else []
        if o: s += f'<path d="{path(o)}" fill=none stroke="var(--c2)" stroke-width=2 stroke-dasharray="5 4"/>'
        s += f'<path d="{path([(X(i), y) for i, y in enumerate(v)])}" fill=none stroke="var(--c1)" stroke-width=2 stroke-linejoin=round />'
        figs += f'<figure><figcaption>{WHAT[k]}</figcaption><svg viewBox="0 0 900 {H + 32}" role=img aria-label="{WHAT[k]} by scene">{s}<line class=h y1=8 y2={8 + H} stroke="var(--u)" style="display:none"/></svg></figure>'
    who = f'the average of {len(readers)} readers' if len(readers) > 1 else 'one reader' if readers else 'the plan'
    key = f'<span><i></i>{who}</span>' + ('<span><i class=b></i>where readers differ</span>' if len(readers) > 1 else '') + (f'<span><i class=d></i>{"the plan" if plan else "expected, by chapter"}</span>' if plan or exp else '')
    rows = [f'Scene {i + 1}, chapter {ch[i]}\n' + '\n'.join(f'{M[k]}: {v[i]:g}' for k, v in enumerate(main)) for i in range(n)]
    tab = '<tr><th>Scene<th>Chapter' + ''.join(f'<th>{m}' for m in M[:len(main)]) + ''.join(f'<tr><td>{i + 1}<td>{ch[i]}' + ''.join(f'<td>{v[i]:g}' for v in main) for i in range(n))
    data = json.dumps(dict(n=n, rows=rows)).replace('<', '\\u003c')
    (book / 'shape.html').write_text(f'<!DOCTYPE html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width"><title>{html.escape(title)}: shape</title><style>{CSS}</style><main><h1>{html.escape(title)}: its shape</h1><p>One point per scene. The numbers below each chart are chapters.</p><p class=key>{key}</p>{figs}<details><summary>All the numbers</summary><div class=w><table>{tab}</table></div></details></main><div id=tip></div><script type="application/json" id=d>{data}</script><script>{JS}</script></html>', encoding='utf-8')
    print('  wrote', book / 'shape.html')

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    try:
        got = {b.name: report(b) for b in (Path(a).resolve() for a in sys.argv[1:])}
    except (jp.Bad, FileNotFoundError, json.JSONDecodeError) as x: sys.exit(f'STOPPED {x}')
    same = {a: [b for b in got if got[b] == a] for a in set(got.values()) if a}
    for a, bs in same.items():
        if len(bs) > 1: print(f'\n<-- LOOK: the same shape, "{a}": ' + ', '.join(bs))
