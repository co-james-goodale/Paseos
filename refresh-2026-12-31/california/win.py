import json,collections
for f in ['sac','fre','ps']:
    d=json.load(open(f'/home/claude/paseos/feeds/{f}.json'))
    ev=d['events']
    late=[e for e in ev if '2027-01-20'<=e['d']<='2027-01-31']
    print(f, 'in window', sum('2026-12-31'<=e['d']<='2027-01-30' for e in ev), 'late jan',len(late), collections.Counter(e['c'] for e in late))
    print(' estate', [(e['d'],e.get('end'),e['n']) for e in ev if e['c']=='estate'])
