import json,re,datetime,collections,sys
TODAY='2026-12-28'; TO='2027-01-27'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def toks(s): return set(w for w in re.findall(r'[a-z0-9]+',s.lower()) if len(w)>2 and w not in {'the','vs','and','san','jose','francisco','basketball','womens','mens','women','men','golden','gate','park','sunday','party','free','day'})
TOWNS={'SoMa':(37.7785,-122.4056),'Union Square':(37.7880,-122.4075),'Mission Bay':(37.7706,-122.3915),'Golden Gate Park':(37.7694,-122.4862),'San Mateo':(37.5630,-122.3255),'Oakland':(37.8044,-122.2712),'Downtown San Jose':(37.3382,-121.8863),'Palo Alto':(37.4419,-122.1430),'Sunnyvale':(37.3688,-122.0363),'Los Gatos':(37.2358,-121.9624)}
def run(name,cands,newvenues):
    d=json.load(open(f'{name}_old.json'))
    vmap={v['name']:v for v in d['venues']}
    added_v=[]
    for v in newvenues:
        if v['name'] not in vmap:
            d['venues'].append(v); vmap[v['name']]=v; added_v.append(v['name'])
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY]
    dropped=len(d['events'])-len(ev)
    added=[]
    for c in cands:
        v=vmap[c['v']]
        dup=[e for e in ev if e['v']==c['v'] and e['d']==c['d'] and (toks(e['n'])&toks(c['n']) or c.get('dupok'))]
        if dup: continue
        c.pop('dupok',None)
        e=dict(c); e['town']=v['town']; e['lat']=v['lat']; e['lng']=v['lng']
        e['id']=slug(f"{c['v']}-{c['d']}-{c['n']}")
        e={k:x for k,x in e.items() if x not in (None,'')}
        ev.append(e); added.append(f"{e['d']} {e['v']} | {e['n']}")
    seen=set(); out=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['v'],e['n'])):
        k=(e['v'],e['d'],e['n'].lower(),e.get('t'))
        if k in seen: continue
        seen.add(k); out.append(e)
    assert all('town' in e and 'lat' in e and 'lng' in e for e in out)
    ids=collections.Counter(e['id'] for e in out); assert max(ids.values())==1, [i for i in ids if ids[i]>1]
    assert len(out)<400
    d['events']=out; d['window']={'from':TODAY,'to':TO}
    d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    txt=json.dumps(d,ensure_ascii=False)
    assert not any(('\u2014' in str(e.get(k,'')) or '--' in str(e.get(k,''))) for e in out for k in ('n','v','desc','t','p'))
    json.dump(d,open(f'{name}_new.json','w'),ensure_ascii=False)
    print(name,'old',len(d['events']) if False else '', 'dropped past',dropped,'added',len(added),'total',len(out),'new venues',added_v)
    for a in added: print('  +',a)
    print(collections.Counter(e['c'] for e in out))
