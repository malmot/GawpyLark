"""compare.py : the planned emotion curve against a blind reader's.

  python3 tools/compare.py BOOK/scenes.json BOOK/reader.json

reader.json is a list with one [standing, tension, curiosity] per scene.
"""
import json, sys
from pathlib import Path
from statistics import mean
if len(sys.argv) != 3: sys.exit(__doc__)
t, r = (json.loads(Path(p).read_text(encoding='utf-8-sig')) for p in sys.argv[1:])
t = [x['target'] for x in t['scenes']][:len(r)]
if len(t) != len(r) or not t: sys.exit(f'STOPPED the reader scored {len(r)} scenes but the plan has {len(t)}')
def corr(a, b):
    ma, mb = mean(a), mean(b)
    d = (sum((x-ma)**2 for x in a) * sum((y-mb)**2 for y in b)) ** .5
    return f'{sum((x-ma)*(y-mb) for x, y in zip(a, b)) / d:.2f}' if d else 'flat, cannot compare'
for i, name in enumerate(['standing', 'tension', 'curiosity']):
    a, b = [x[i] for x in t], [x[i] for x in r]
    print(f'{name:10} planned {a} reader {b} same shape (1 is perfect): {corr(a, b)}. Off by 3 or more in scenes:', [k+1 for k in range(len(a)) if abs(a[k]-b[k]) >= 3] or 'none')
