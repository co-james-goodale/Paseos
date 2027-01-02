import json,re,sys,datetime,collections
raw,cand,out=sys.argv[1],sys.argv[2],sys.argv[3]
line=[l for l in open(raw) if l.strip()][0]; d=json.loads(line[line.find('{'):])['data']
today='2027-01-02'; to='2027-02-01'
venues={v['name']:v for v in d['venues']}
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return set(w for w in re.findall(r'[a-z0-9]+',s.lower()) if len(w)>2 and w not in ('the','and','with','live','concert','tour','play','musical'))
ev=[e for e in d['events'] if (e.get('end') or e['d'])>=today]
past=len(d['events'])-len(ev)
# dedupe existing same venue+date with overlapping names
seen={};ded=[]
for e in ev:
    k=(e['v'],e['d'])
    dup=False
    for o in seen.get(k,[]):
        a,b=norm(o['n']),norm(e['n'])
        if a and b and (a<=b or b<=a): dup=True
    if dup: continue
    seen.setdefault(k,[]).append(e); ded.append(e)
removed_dups=len(ev)-len(ded); ev=ded
newv=json.load(open(cand)).get('venues',[])
for v in newv:
    if v['name'] not in venues: d['venues'].append(v); venues[v['name']]=v
added=collections.Counter()
for c in json.load(open(cand))['events']:
    if c['d']<today: continue
    k=(c['v'],c['d']); a=norm(c['n'])
    if c['v']=='Murat Theatre at Old National Centre' and any(a and (a<=norm(o['n']) or norm(o['n'])<=a) for o in seen.get(('Old National Centre',c['d']),[])): continue
    if any(a and (a<=norm(o['n']) or norm(o['n'])<=a) for o in seen.get(k,[])): continue
    v=venues[c['v']]
    c.setdefault('town',v['town']); c.setdefault('lat',v['lat']); c.setdefault('lng',v['lng'])
    c['id']=slug(c['v']+'-'+c['d']+'-'+c['n'])
    seen.setdefault(k,[]).append(c); ev.append(c); added[c['c']]+=1
ids=set()
for e in ev:
    assert re.fullmatch(r'[a-z0-9-]+',e['id']) and e.get('town') and e.get('lat') is not None
    for f in ('n','desc','v'):
        if f in e: assert '\u2014' not in e[f] and '--' not in e[f], e
ev.sort(key=lambda e:(e['d'],e['v'],e['n']))
d['events']=ev
d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
d['window']={'from':today,'to':to}
json.dump(d,open(out,'w'),ensure_ascii=False)
print('past dropped',past,'dups removed',removed_dups,'added',dict(added),'total',len(ev),'venues',len(d['venues']))
print(collections.Counter(e['c'] for e in ev))
