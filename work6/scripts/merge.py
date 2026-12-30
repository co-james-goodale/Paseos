import json,re,sys,datetime
W='/home/claude/paseos/work6/'
TODAY='2026-12-30'; TO='2027-01-29'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def run(old,new_events,new_venues,out):
    d=json.load(open(W+old)); n0=len(d['events'])
    ev=[e for e in d['events'] if max(e['d'],e.get('end') or '')>=TODAY]
    vmap={v['name']:v for v in d['venues']}
    for v in new_venues:
        if v['name'] not in vmap: d['venues'].append(v); vmap[v['name']]=v; print('new venue',v['name'])
    keys={(e['v'],e['d'],norm(e['n'])) for e in ev}
    added=0
    for e in new_events:
        k=(e['v'],e['d'],norm(e['n']))
        # fuzzy: same venue/date and name prefix overlap
        dup=k in keys or any(x['v']==e['v'] and x['d']==e['d'] and (norm(x['n'])[:10]==norm(e['n'])[:10]) for x in ev)
        if dup: print('dup',e['d'],e['n']); continue
        v=vmap[e['v']]; e['town']=v['town']; e['lat']=v['lat']; e['lng']=v['lng']
        e['id']=slug(e['v']+'-'+e['d']+'-'+e['n'])
        ev.append(e); keys.add(k); added+=1; print('add',e['d'],e['n'])
    ev.sort(key=lambda e:(e['d'],e['n']))
    for e in ev:
        for f in ('n','desc','v'):
            if f in e: e[f]=e[f].replace('\u2014',', ').replace('--','-')
        assert e.get('town') and e.get('lat') is not None
    d['events']=ev; d['updatedAt']=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    d['window']={'from':TODAY,'to':TO}
    json.dump(d,open(W+out,'w'),ensure_ascii=False)
    import collections
    print(out,'before',n0,'after',len(ev),'added',added,collections.Counter(e['c'] for e in ev))
