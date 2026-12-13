"""Lahman players of 1900-2025 -> their MLBAM ids (Chadwick register), for the headshots. Writes ids_era.txt and map_era.txt."""
import sys, csv, glob, os
lah, reg = sys.argv[1], sys.argv[2]
seen = set()
for f in ('Batting.csv', 'Pitching.csv'):
    for r in csv.DictReader(open(os.path.join(lah, f), encoding='utf-8', errors='replace')):
        try:
            if int(r['yearID']) >= 1900: seen.add(r['playerID'])
        except: pass
bb = {}
for r in csv.DictReader(open(os.path.join(lah, 'People.csv'), encoding='utf-8', errors='replace')):
    if r['playerID'] in seen: bb[r.get('bbrefID') or r['playerID']] = r['playerID']
m = {}
for f in glob.glob(os.path.join(reg, '**', 'people-*.csv'), recursive=True):
    for r in csv.DictReader(open(f, encoding='utf-8', errors='replace')):
        if r.get('key_bbref') in bb and r.get('key_mlbam'): m[bb[r['key_bbref']]] = r['key_mlbam']
with open('map_era.txt', 'w') as o:
    for k, v in sorted(m.items()): o.write('%s %s\n' % (k, v))
have = set(open('ids.txt').read().split()) if os.path.exists('ids.txt') else set()
ids = sorted(set(m.values()) - have, key=int)
open('ids_era.txt', 'w').write('\n'.join(ids) + '\n')
print('players since 1900: %d, with MLBAM ids: %d, new headshots to fetch: %d' % (len(seen), len(m), len(ids)))
