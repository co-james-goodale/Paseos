import json,re,datetime,collections,sys
W='/home/claude/paseos/work/'
TODAY='2026-12-25'; TO='2027-01-24'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def fz(n):
    for p in ('candlelight','the'):
        if n.startswith(p): n=n[len(p):]
    return n[:8]
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower().replace('&','and'))
TOWNS={'Downtown':(38.5816,-121.4944),'West Sacramento':(38.5805,-121.5302),'Roseville':(38.7521,-121.2880),'Davis':(38.5449,-121.7405),
'Fresno':(36.7378,-119.7871),'Tower District':(36.7570,-119.7990),'Clovis':(36.8252,-119.7029),
'Palm Springs':(33.8303,-116.5453),'Rancho Mirage':(33.7397,-116.4128),'Palm Desert':(33.7222,-116.3745),'La Quinta':(33.6634,-116.3100),'Indio':(33.7206,-116.2156)}
def run(key,new,newvenues):
    d=json.load(open(W+key+'_old.json'))
    V={v['name']:v for v in d['venues']}
    for nv in newvenues:
        if nv['name'] not in V: d['venues'].append(nv); V[nv['name']]=nv
    old_n=len(d['events'])
    ev=[e for e in d['events'] if max(e['d'],e.get('end',''))>=TODAY]
    past=old_n-len(ev)
    # extend weekly markets
    series=collections.defaultdict(list)
    for e in ev:
        if e['c']=='markets': series[(e['n'],e['v'])].append(e)
    ext=0
    for k,lst in series.items():
        lst.sort(key=lambda e:e['d'])
        if len(lst)<2 or lst[-1].get('end'): continue
        ds=[datetime.date.fromisoformat(e['d']) for e in lst]
        if any((b-a).days%7 for a,b in zip(ds,ds[1:])): continue
        if (ds[-1]-ds[-2]).days!=7: continue
        last=lst[-1]; nd=ds[-1]+datetime.timedelta(7)
        while nd.isoformat()<=TO:
            e=dict(last); e['d']=nd.isoformat(); e['id']=slug(e['v'])+'-'+e['d']+'-'+slug(e['n']); ev.append(e); ext+=1
            nd+=datetime.timedelta(7)
    keys={(e['v'],e['d'],norm(e['n'])) for e in ev}
    byvd=collections.defaultdict(list)
    for e in ev: byvd[(e['v'],e['d'])].append(norm(e['n']))
    added=[];dup=0
    for x in new:
        v=V[x['v']]
        nn=norm(x['n'])
        if (x['v'],x['d'],nn) in keys or any(fz(nn) in o or fz(o) in nn for o in byvd[(x['v'],x['d'])]): dup+=1; continue
        e={'id':slug(x['v'])+'-'+x['d']+'-'+slug(x['n']),'d':x['d'],'t':x.get('t') or 'See listing','n':x['n'],'v':x['v'],'c':x['c']}
        for f in('end','sp','p','desc'):
            if x.get(f): e[f]=x[f]
        e.update(u=x['u'],s=x['s'],town=v['town'],lat=v['lat'],lng=v['lng'])
        ev.append(e); keys.add((x['v'],x['d'],nn)); byvd[(x['v'],x['d'])].append(nn); added.append(e)
    ids=set();out=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['t'],e['n'])):
        if e['id'] in ids: continue
        ids.add(e['id']); out.append(e)
        assert e.get('town') and e.get('lat') and e.get('lng'), e
        for f in ('n','desc'):
            assert '\u2014' not in e.get(f,'') and '--' not in e.get(f,''), e
    d['events']=out
    d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    d['window']={'from':TODAY,'to':TO}
    json.dump(d,open(W+key+'_new.json','w'),ensure_ascii=False,separators=(',',':'))
    print(key,'old',old_n,'past',past,'ext',ext,'added',len(added),'dup',dup,'final',len(out))
    print(' cats',dict(collections.Counter(e['c'] for e in added)), 'ext-markets', ext)
    return added
