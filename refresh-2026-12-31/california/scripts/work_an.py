import json,sys,collections
for f in ['sac','fre','ps']:
    for line in open(f'/home/claude/paseos/feeds/{f}.raw'):
        line=line.strip()
        if not line.startswith('{'):
            i=line.find('{'); 
            if i<0: continue
            line=line[i:]
        o=json.loads(line)
        d=o.get('data',o)
        json.dump(d,open(f'/home/claude/paseos/feeds/{f}.json','w'))
        ev=d['events']
        print(f,o.get('version'),d.get('window'),len(ev),len(d['venues']),collections.Counter(e['c'] for e in ev))
        print(' dates',min(e['d'] for e in ev),max(e['d'] for e in ev), sum(e['d']<'2026-12-31' for e in ev),'past')
        print(' srcs',collections.Counter(e['s'] for e in ev).most_common(25))
