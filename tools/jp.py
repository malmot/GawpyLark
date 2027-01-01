"""jp.py : tools for the Japanese books. Standard library only.

  python3 tools/jp.py check BOOK            every word known or explained, furigana, polite form, new words per chapter
  python3 tools/jp.py build BOOK            make BOOK/index.html, the page to read
  python3 tools/jp.py text  BOOK [--through N] [--japanese]    plain text for a fresh reader
  python3 tools/jp.py words BOOK            words and patterns the reader already has before this book

BOOK is a folder such as series/only-the-words/books/01-the-notebook
"""
import collections, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUN = '。、「」！？…『』（）・'
POLITE = ('です', 'でした', 'でしょう', 'ます', 'ません', 'ました', 'ましょう', 'まして')
KANJI = '一-龥々'
e = html.escape

class Bad(Exception): pass

# ---------- reading the files ----------
def jload(p): return json.loads(Path(p).read_text(encoding='utf-8-sig'))

def lex(p):
    d = {}
    for n, l in enumerate(Path(p).read_text(encoding='utf-8-sig').splitlines(), 1):
        if not l.strip() or l[0] == '#': continue
        f = l.split('\t')
        if len(f) < 4: raise Bad(f'{p} line {n}: needs word, furigana, sound, meaning, separated by tabs')
        if f[0] in d: raise Bad(f'{p} line {n}: {f[0]} is listed twice')
        d[f[0]] = dict(ruby=f[1], rom=f[2], gl=f[3], base=f[4].strip() if len(f) > 4 and f[4].strip() else f[0])
    return d

def toks(jp, where):
    out = []
    for g in jp.split():
        grp = []
        for t in g.split('+'):
            m = re.fullmatch('([' + PUN + ']*)([^' + PUN + r'{}]*)(?:\{(.*?)\})?([' + PUN + ']*)', t)
            if not m: raise Bad(f'{where}: cannot read "{t}". Put a space or + between words')
            grp.append(m.groups())
        out.append(grp)
    return out

def parse(p):
    ch, mode = [], 's'
    for n, l in enumerate(Path(p).read_text(encoding='utf-8-sig').splitlines(), 1):
        l = l.strip(); where = f'{Path(p).name} line {n}'
        if not l: continue
        try:
            if l[0] == '#':
                a, b = l[1:].split('|'); mode = 's'
                ch.append(dict(t=a.strip(), e=b.strip(), story=[], own=None, red=None, pats=[])); continue
            c = ch[-1]
            if l == '--': c['story'].append(None); continue
            if l[0] == '@':
                a, b = l[1:].rsplit('|', 1); mode = 'd'
                c['pats'].append(dict(f=a.strip(), e=b.strip(), drill=[], note='')); continue
            if l[0] == '!': c['pats'][-1]['note'] = l[1:].strip(); continue
            if l[0] == '?': last.append(l[1:].strip()); continue
            red, own = l[0] == '>', l[0] == '<'
            jp, en = l.lstrip('<> ').rsplit(' = ', 1)
        except (ValueError, IndexError):
            raise Bad(f'{where}: not in the book format. See method/book-format.md')
        last = []   # the line's own ? notes
        row = (toks(jp, where), en.strip(), last)
        if red: c['red'] = row
        elif own: c['own'] = row
        elif mode == 'd': c['pats'][-1]['drill'].append(row)
        else: c['story'].append(row)
    if not ch: raise Bad(f'{p} has no chapters yet')
    return ch

def words(row): return [t[1] for g in row[0] for t in g if t[1]]
def lines(c): return [r for r in c['story'] if r] + [c[k] for k in ('own', 'red') if c[k]]
def drills(c): return [r for p in c['pats'] for r in p['drill']]

def speaker(r):
    """The name in front of the English of a bare spoken line, or None. The page shows it in Japanese too."""
    m = re.match(r'([^:“”]+): ', r[1]) if '「' in r[0][0][0][0] else None
    return m and m[1]

def names(book, L):
    """{English label: word in the lexicon}. "speakers" in series.json adds any that are not simply a word's meaning."""
    N = {d['gl']: w for w, d in L.items() if d['gl'][:1].isupper()}
    N.update(jload(book.parent.parent / 'series.json').get('speakers', {}))
    return {k: w for k, w in N.items() if w in L}

def books_of(series):
    return sorted((p for p in (series / 'books').glob('[0-9]*') if p.is_dir()), key=lambda p: int(re.match(r'\d+', p.name)[0]))

def number(book): return int(re.match(r'\d+', book.name)[0])

def earlier(book, trail=()):
    """Books the reader is assumed to have read: same series before this one, plus what series.json assumes."""
    series = book.parent.parent
    if series in trail: raise Bad(f'{series.name} assumes itself')
    out = []
    for a in jload(series / 'series.json').get('assumes', []):
        s = ROOT / 'series' / a['series']
        if not (s / 'series.json').exists(): raise Bad(f'{series.name}/series.json assumes an unknown series: {a["series"]}')
        bs = [b for b in books_of(s) if number(b) <= a['through_book']]
        if bs:
            for x in earlier(bs[-1], trail + (series,)) + [bs[-1]]:
                if x not in out: out.append(x)
    for b in books_of(series):
        if number(b) < number(book) and (b / 'book.txt').exists() and b not in out: out.append(b)
    return out

def state(book):
    """(lexicon, known words, counts, patterns) from everything read before this book."""
    L, known, cnt, pats, dup = {}, set(), collections.Counter(), [], []
    for b in earlier(book):
        for w, d in lex(b / 'lexicon.tsv').items(): L.setdefault(w, d)
        for c in parse(b / 'book.txt'):
            for r in lines(c):
                for w in words(r):
                    if w in L: known.add(L[w]['base']); cnt[L[w]['base']] += 1
            pats += [(b.name, p['f'], p['e']) for p in c['pats']]
    own = lex(book / 'lexicon.tsv') if (book / 'lexicon.tsv').exists() else {}
    for w, d in own.items():
        if w in L: dup.append(w)
        L[w] = d
    return L, known, cnt, pats, dup, own

# ---------- the ? on every line ----------
def grammar():
    edge, edge2 = r'(?:(?<!\w)|(?!\w))', r'(?:(?!\w)|(?<!\w))'   # a marked part is made of whole words
    out, N = [], r'(?:[^\s「」『』。、？！…]+\+の(?:\{\w+\})? )*[^\s「」『』。、？！…{}]+?(?:\{[^}]*\})?'
    rows = [l.rstrip('\n') for l in (ROOT / 'tools' / 'grammar.txt').read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('# ')]
    if len(rows) % 3: raise Bad('tools/grammar.txt: every entry needs three lines')
    for p, head, body in zip(*[iter(rows)] * 3):
        if p != '*':
            k, x = [0], [0]
            def name(m):
                c, t = (x, 'x') if m[0] == '«' else (k, 'g'); c[0] += 1; return f'(?P<{t}{c[0]}>' + (edge if t == 'x' else '')
            p = re.sub(r'«|(?<!\\)\((?!\?)', name, p).replace('»', edge2 + ')')
            p = re.sub(r'(?<![A-Za-z<\\])([WNC])(?![A-Za-z>])', lambda m: {'W': r'[^\s+「」『』。、？！…{}]*', 'N': N, 'C': '[^。「」『』？]+?'}[m[1]], p)
            try: p = re.compile(p)
            except re.error as x: raise Bad(f'tools/grammar.txt, {head}: {x}')
        out.append((p, head, body))
    return out

def explain(r, L, G):
    """([(heading, explanation)], words whose grammar nothing explains) for one line."""
    s, need = '', []
    for g in r[0]:
        s += ' ' if s else ''
        for k, (a, w, gl, z) in enumerate(g):
            s += ('+' if k else '') + a
            if w and (k or (w in L and L[w]['base'] != w)): need.append((len(s), len(s) + len(w), w))
            s += w + (f'{{{gl}}}' if gl else '') + z
    clean = lambda t: re.sub(r'\{.*?\}', '', re.sub(r'(?<=[ぁ-んァ-ヶー一-龥])[a-z]+', '', t)).replace('+', '').replace('_', ' ').strip(' …')
    def fill(t, m):
        def one(q):
            v = m[f'g{q[2]}']
            if q[1] == '$': return clean(v)
            b = L[L[v]['base']] if v in L else None
            return f"{plain(b['ruby'])} ({b['gl']})" if b else clean(v)
        return re.sub(r'([$@])(\d)', one, t)
    done, out = set(), []
    for p, head, body in G:
        if p == '*':
            if not out and not r[2]: out.append((head, body))
            continue
        first = True
        for m in p.finditer(s):
            spans = [m.span(k) for k in m.groupdict() if k[0] == 'x' and m[k] is not None]
            hit = {i for a, b in spans for i in range(a, b)}
            if hit & done: continue
            done |= hit
            if first: out.append((head, fill(body, m))); first = False
    return [('', t) for t in r[2]] + out, [w for a, b, w in need if not set(range(a, b)) <= done]

# ---------- furigana ----------
def RB(x): return re.sub('([' + KANJI + r'0-9]+)\[([ぁ-んァ-ヶー]+)\]', r'<ruby>\1<rt>\2</rt></ruby>', x.replace('_', ' '))
def plain(x): return re.sub(r'\[.*?\]', '', x.replace('_', ' '))

def auto(L, extra):
    """Adds furigana to words inside chapter titles, patterns and notes."""
    M = {re.sub('[a-z]+$', '', k).replace('_', ' '): RB(d['ruby']) for k, d in L.items() if '[' in d['ruby'] and not k.isdigit() and re.search('[' + KANJI + ']', k)}
    M.update({k: RB(v) for k, v in extra.items()})
    if not M: return e
    rx = re.compile('|'.join(map(re.escape, sorted(M, key=len, reverse=True))))
    return lambda x: rx.sub(lambda m: M[m[0]], e(x))

def bare(h): return re.findall('[' + KANJI + ']+', re.sub('<ruby>.*?</ruby>', '', h))

# ---------- commands ----------
def check(book):
    B, meta = parse(book / 'book.txt'), jload(book / 'book.json')
    L, known, before, _, dup, own = state(book)
    seen, cnt, bad, tot, used = {}, collections.Counter(), 0, 0, set()
    fine = set(meta.get('not_polite', []))
    def problem(*a):
        nonlocal bad; bad += 1; print('PROBLEM', *a)
    for w in dup: problem('already in an earlier lexicon, remove it here (use {meaning} in the text for a new sense):', w)
    for w, d in own.items():
        k = re.sub('[a-z]+$', '', w)
        if re.search('[' + KANJI + ']', w) and plain(d['ruby']) != k.replace('_', ' '): problem('furigana does not match the word:', w, d['ruby'])
        if re.search('[' + KANJI + ']', re.sub('[' + KANJI + r'0-9]+\[[ぁ-んァ-ヶー]+\]', '', d['ruby'])): problem('kanji without furigana:', w, d['ruby'])
        if d['base'] not in L: problem('dictionary form is not in the lexicon:', w, '->', d['base'])
    def polite(w): return w.endswith(POLITE) and w not in fine
    A, N, G = auto(L, meta.get('note_readings', {})), names(book, L), grammar()
    for i, c in enumerate(B, 1):
        for x in [c['t']] + [y for p in c['pats'] for y in (p['f'], p['note'])]:
            for k in bare(A(x)): problem(f'chapter {i}: kanji without furigana in a title, pattern or note:', k)
        if not meta.get('polite_taught'):
            for r in drills(c):
                for w in words(r):
                    if polite(w): problem(f'chapter {i}: polite form in a drill:', w)
        if not meta.get('polite_narration'):
            depth = 0
            for r in c['story']:
                for g in (r[0] if r else []):
                    for a, w, _, z in g:
                        depth += sum(a.count(q) for q in '「『')
                        if w and depth <= 0 and polite(w): problem(f'chapter {i}: polite form in narration:', w)
                        depth = max(0, depth - sum((a + z).count(q) for q in '」』') + sum(z.count(q) for q in '「『'))
                if r and depth: problem(f'chapter {i}: a quotation is not closed on its line:', r[1]); depth = 0
        shown = known | {L[w]['base'] for x in B[:i] for r in lines(x) for w in words(r) if w in L}
        for r in lines(c) + drills(c):
            if '「' not in r[0][0][0][0]: continue
            who, flat = speaker(r), [t for g in r[0] for t in g]
            end = max((n for n, t in enumerate(flat) if '」' in t[0] + t[3]), default=len(flat))
            if who is None:
                if not any(t[1] for t in flat[end + 1:]): problem(f'chapter {i}: nobody is named for a spoken line. Start its English with the name and a colon:', r[1])
            elif who not in N: problem(f'chapter {i}: no Japanese name for the label "{who}". Add it to "speakers" in series.json')
            elif L[N[who]]['base'] not in shown: problem(f'chapter {i}: a label names somebody the story has not named yet:', who)
        for r in lines(c) + drills(c):
            xs, left = explain(r, L, G)
            for w in left: problem(f'chapter {i}: the ? does not explain {w} in this line. Add it to tools/grammar.txt:', r[1])
            for x in xs:
                for k in bare(A(x[0] + x[1])): problem(f'chapter {i}: kanji without furigana in the ? of "{r[1]}":', k)
        new, chars = [], 0
        for part, rs in (('story', lines(c)), ('drill', drills(c))):
            for r in rs:
                if part == 'story': chars += sum(map(len, words(r)))
                for w in words(r):
                    if w not in L: problem(f'chapter {i}: not in the lexicon:', w); continue
                    b = L[w]['base']; used.add(w)
                    if b not in known and b not in seen:
                        if part == 'drill': problem(f'chapter {i}: a drill uses a word the story has not shown:', w)
                        seen[b] = i; new.append(b)
                    if part == 'story': cnt[b] += 1
        tot += chars
        print(f"chapter {i:2}  lines {len(lines(c)):3}  characters {chars:5}  new words {len(new):2}  {' '.join(new)}")
    print(f'\ntotal: {tot} characters, {len(seen)} new words, {len(known | set(seen))} known by the end, {bad} problems')
    few = [f'{w} {cnt[w]}' for w in seen if cnt[w] < 3]
    if few: print('new words met under 3 times:', ', '.join(few))
    print('new words met 8 or more times:', sum(cnt[w] >= 8 for w in seen), 'of', len(seen))
    if known: print('words from earlier books that came back:', len(known & set(cnt)), 'of', len(known))
    left = [w for w in own if w not in used]
    if left: print('in the lexicon but never used:', ', '.join(left))
    return bad

def build(book):
    B, meta, sj = parse(book / 'book.txt'), jload(book / 'book.json'), jload(book.parent.parent / 'series.json')
    L, known, *_ = state(book)
    missing = {w for c in B for r in lines(c) + drills(c) for w in words(r) if w not in L}
    if missing: raise Bad('not in the lexicon: ' + ' '.join(sorted(missing)))
    seen, A, hlp = set(known), auto(L, meta.get('note_readings', {})), meta.get('help', {})
    sound, mean, furi = hlp.get('sounds', 'all'), hlp.get('meanings', 'all'), hlp.get('furigana', 'all')
    show = lambda how, b: how == 'all' or (how == 'new' and b not in known)
    N, G = names(book, L), grammar()
    def row(r):
        g, who = '', speaker(r)
        if who:
            if who not in N: raise Bad(f'no Japanese name for the label "{who}". Add it to "speakers" in series.json')
            d = L[N[who]]; b = d['base']
            j = RB(d['ruby']) if show(furi, b) else e(plain(d['ruby']))
            g = f'<span class="t who"><b>{j}</b>' + (f'<i>{e(d["rom"])}</i>' if show(sound, b) else '') + (f'<u>{e(d["gl"])}</u>' if show(mean, b) else '') + '</span>'
        for grp in r[0]:
            g += '<span class=g>'
            for p, w, gl, q in grp:
                if not w: g += f'<span class=t><b>{e(p + q)}</b></span>'; continue
                d = L[w]; b = d['base']; new = ' n' if b not in seen else ''; seen.add(b)
                j = RB(d['ruby']) if show(furi, b) else e(plain(d['ruby']))
                i = f'<i>{e(d["rom"])}</i>' if show(sound, b) else ''
                u = f'<u>{e((gl or d["gl"]).replace("_", " "))}</u>' if gl or show(mean, b) else ''
                g += f'<span class="t{new}"><b>{e(p)}<em>{j}</em>{e(q)}</b>{i}{u}</span>'
            g += '</span>'
        en = r[1]
        if who: a, b = en.split(': ', 1); en = f'<small>{e(a)}</small> {e(b)}'
        else: en = e(en)
        x = ''.join(f'<p>{"<b>" + A(h) + "</b> " if h else ""}{A(t)}</p>' for h, t in explain(r, L, G)[0])
        return f'<div class="r "><button class=q aria-expanded=false aria-label="Explain the grammar">?</button><p class=j lang=ja>{g}</p><p class=e>{en}</p><div class=x hidden>{x}</div></div>'
    out = ''
    for i, c in enumerate(B, 1):
        k = len(seen); body = ''.join('<hr>' if r is None else row(r) for r in c['story'])
        red = ''
        if c['own']: red += f'<div class=own><p>{e(meta.get("own_label", "In the notebook"))}</p>{row(c["own"])}</div>'
        if c['red']: red += f'<p>{e(meta.get("red_label", "In red ink"))}</p>{row(c["red"])}'
        n = len(seen) - k
        if red: red = f'<aside class=red>{red}</aside>'
        ps = ''.join(f'<section class=pat><h3>Pattern</h3><p class=f lang=ja>{A(p["f"])}</p><p>{e(p["e"])}</p>' + ''.join(map(row, p['drill'])) + f'<p class=note>{A(p["note"])}</p></section>' for p in c['pats'])
        out += f'<article id=c{i}><header><h2 lang=ja>{A(c["t"])}</h2><p>Chapter {i}. {e(c["e"])}. <span>{n} new words</span></p></header>{body}\n{red}{ps}</article>'
    cover = book / 'cover.svg'
    fill = dict(SERIES=e(sj['title']), TITLE=e(meta['title']), JA=A(meta.get('title_ja', '')),
        SUB=f'{e(meta.get("subtitle", ""))} Book {number(book)} of <em>{e(sj["title"])}</em>: {len(B)} chapters, {len(seen) - len(known)} new words.',
        INTRO=''.join(f'<p>{A(x)}</p>' for x in meta.get('intro', [])), COVER=cover.read_text(encoding='utf-8') if cover.exists() else '',
        NAV=''.join(f'<a href="#c{i}">{i}</a>' for i in range(1, len(B) + 1)), BODY=out)
    t = (ROOT / 'tools' / 'template.html').read_text(encoding='utf-8')
    t = re.sub('%%([A-Z]+)%%', lambda m: fill[m[1]], t)
    (book / 'index.html').write_text(t, encoding='utf-8')
    print('wrote', book / 'index.html')

def text(book, args):
    L = state(book)[0]; N = names(book, L)
    n = int(args[args.index('--through') + 1]) if '--through' in args else 10**6
    for i, c in enumerate(parse(book / 'book.txt')[:n], 1):
        print(f"\n# Chapter {i}: {c['t']} ({c['e']})")
        for r in c['story'] + [c[k] for k in ('own', 'red') if c[k]]:
            if r is None: print('\n---'); continue
            jp = ''.join(a + re.sub('[a-z]+$', '', w).replace('_', '') + z for g in r[0] for a, w, _, z in g)
            who = speaker(r)
            if who: jp = plain(L[N[who]]['ruby']) + jp if who in N else jp
            print(('(written) ' if r is c['own'] else '(in red) ' if r is c['red'] else '') + jp + ('' if '--japanese' in args else '  = ' + r[1]))

def known_words(book):
    L, known, cnt, pats, *_ = state(book)
    if not known: print('This is the first book: the reader knows nothing yet.'); return
    show = lambda ws: '  '.join(f"{plain(L[w]['ruby'])}={L[w]['gl']}({cnt[w]})" for w in ws)
    print(f'{len(known)} known words. The number is how often each has been met.')
    print('\nNEED MORE MEETINGS (under 8):\n' + show(sorted((w for w in known if cnt[w] < 8), key=lambda w: cnt[w])))
    print('\nMET 8 OR MORE TIMES:\n' + show(sorted((w for w in known if cnt[w] >= 8), key=lambda w: -cnt[w])))
    print('\nPATTERNS TAUGHT:'); [print(f' {b}: {f} | {x}') for b, f, x in pats]

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 3 or sys.argv[1] not in ('check', 'build', 'text', 'words'): sys.exit(__doc__)
    cmd, book = sys.argv[1], Path(sys.argv[2]).resolve()
    try:
        if not (book / 'book.json').exists(): raise Bad(f'no book.json in {book}')
        if cmd == 'check': sys.exit(1 if check(book) else 0)
        {'build': lambda: build(book), 'text': lambda: text(book, sys.argv[3:]), 'words': lambda: known_words(book)}[cmd]()
    except (Bad, FileNotFoundError, json.JSONDecodeError) as x: sys.exit(f'STOPPED {x}')
