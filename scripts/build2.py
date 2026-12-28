import json,re,sys,datetime
W='/home/claude/paseos/work/'
TODAY='2026-12-28'; TO='2027-01-27'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def run(src,out,area,new,newvenues,towns):
    d=json.load(open(W+src)); old=len(d['events'])
    vmap={v['name']:v for v in d['venues']}
    for nv in newvenues:
        if nv['name'] not in vmap: d['venues'].append(nv); vmap[nv['name']]=nv; print('new venue',nv['name'])
    ev=[e for e in d['events'] if max(e['d'],e.get('end') or '')>=TODAY]
    keys={(norm(e['v']),e['d'],norm(e['n'])) for e in ev}
    added=0
    for e in new:
        v=vmap[e['v']]
        e.setdefault('town',v['town']); e.setdefault('lat',v['lat']); e.setdefault('lng',v['lng'])
        assert e['town'] in towns, e
        e['id']=slug(e['v']+'-'+e['d']+'-'+e['n'])
        k=(norm(e['v']),e['d'],norm(e['n']))
        if k in keys: print('dup',e['n']); continue
        keys.add(k); ev.append(e); added+=1
    ids=set()
    for e in ev:
        assert e['town'] and e['lat'] is not None and e['lng'] is not None
        assert '\u2014' not in json.dumps(e) and '--' not in (e.get('desc','')+e['n'])
        while e['id'] in ids: e['id']+='-2'
        ids.add(e['id'])
    ev.sort(key=lambda e:(e['d'],e['n']))
    assert len(ev)<450 and len(ev)>=old/2
    d['events']=ev; d['updatedAt']=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    d['window']={'from':TODAY,'to':TO}; d['area']=area
    json.dump(d,open(W+out,'w'),ensure_ascii=False)
    import collections
    print(out,'old',old,'kept',len(ev)-added,'added',added,'total',len(ev),dict(collections.Counter(e['c'] for e in ev)))
