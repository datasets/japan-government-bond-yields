#!/usr/bin/env python3
"""Japanese government bond yields by maturity, every business day since 1974, from Japan's Ministry of Finance.

python3 scripts/build.py            fetch both files, save them in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, gzip, io, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/'
# all months up to last month, then the current month
FILES = {'jgbcme_all.csv': 'historical/jgbcme_all.csv', 'jgbcme.csv': 'jgbcme.csv'}
HEAD = 'Date,1Y,2Y,3Y,4Y,5Y,6Y,7Y,8Y,9Y,10Y,15Y,20Y,25Y,30Y,40Y'.split(',')

def rows(name):
    f = ROOT / 'archive' / f'{name}.gz'
    if '--offline' not in sys.argv:
        req = urllib.request.Request(BASE + FILES[name], headers={'User-Agent': 'DataHub (+https://datahub.io)'})
        for i in range(5):
            try: body = urllib.request.urlopen(req, timeout=120).read(); break
            except OSError as e:
                if i == 4 or 400 <= getattr(e, 'code', 500) < 500: raise
                time.sleep(10 * (i + 1))
        f.write_bytes(gzip.compress(body, mtime=0))
    lines = list(csv.reader(io.StringIO(gzip.decompress(f.read_bytes()).decode('utf-8', 'replace'))))
    assert '(Unit : %)' in lines[0][-1] and lines[1] == HEAD, (name, lines[:2])
    for r in lines[2:]:
        if re.fullmatch(r'\d{4}/\d{1,2}/\d{1,2}', r[0]):
            y, m, d = map(int, r[0].split('/'))
            assert len(r) == len(HEAD), r
            cells = ['' if c == '-' else c for c in r[1:]]
            assert all(c == '' or -2 < float(c) < 15 for c in cells), r
            yield f'{y}-{m:02}-{d:02}', cells
        else: assert not any(r[1:]), r   # the note at the foot of the file

table = {}
for name in FILES:
    for day, cells in rows(name):
        assert table.get(day, cells) == cells, f'{day} differs between the two files'
        table[day] = cells
days = sorted(table)
assert days[0] == '1974-09-24' and len(days) > 13300, (days[0], len(days))
with open(ROOT / 'data' / 'yields.csv', 'w', newline='') as f:
    csv.writer(f, lineterminator='\n').writerows([['date', *[f'yield_{h[:-1]}_year' for h in HEAD[1:]]], *[[d, *table[d]] for d in days]])
print('yields.csv', len(days), 'days, to', days[-1])
