import json,sys
raw,local=sys.argv[1],sys.argv[2]
for line in open(raw):
    i=line.find('{')
    if i<0: continue
    try: o=json.loads(line[i:])
    except: continue
    r=o.get('data',o)
L=json.load(open(local))
print('remote',len(r['events']),'local',len(L['events']))
print('ids equal',[e['id'] for e in r['events']]==[e['id'] for e in L['events']])
print('events deep equal',r['events']==L['events'],'venues equal',r['venues']==L['venues'],'window',r['window']==L['window'],'updatedAt',r['updatedAt']==L['updatedAt'],'area',r['area']==L['area'])
if r['events']!=L['events']:
    for a,b in zip(r['events'],L['events']):
        if a!=b: print('DIFF',a,b)
