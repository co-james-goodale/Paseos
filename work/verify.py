import json,sys
raw,local=sys.argv[1],sys.argv[2]
for line in open(raw):
    i=line.find('{'); 
    if i<0: continue
    try: obj=json.loads(line[i:])
    except Exception: continue
    if 'data' in obj: remote=obj['data']; break
loc=json.load(open(local))
print('equal_full:', remote==loc)
print('events remote/local:',len(remote['events']),len(loc['events']),'venues:',len(remote['venues']),len(loc['venues']))
ri=[e['id'] for e in remote['events']]; li=[e['id'] for e in loc['events']]
print('ids identical (order):',ri==li,' missing:',set(li)-set(ri),' extra:',set(ri)-set(li))
if remote!=loc:
    for a,b in zip(remote['events'],loc['events']):
        if a!=b: print('DIFF',a['id'],{k:(a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k)})
    for k in remote:
        if k not in('events',) and remote[k]!=loc.get(k): print('field diff',k)
