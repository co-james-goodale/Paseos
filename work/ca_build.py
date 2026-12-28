import json,re,sys,collections,datetime
TOWNS={'sac':{'Downtown':(38.5816,-121.4944),'Old Sacramento':(38.5843,-121.5049),'Midtown':(38.5738,-121.4790),'East Sacramento':(38.5700,-121.4550),'West Sacramento':(38.5805,-121.5302),'Roseville':(38.7521,-121.2880),'Folsom':(38.6780,-121.1761),'Elk Grove':(38.4088,-121.3716),'Davis':(38.5449,-121.7405)},
'fre':{'Fresno':(36.7378,-119.7871),'Tower District':(36.7570,-119.7990),'Clovis':(36.8252,-119.7029),'Madera':(36.9613,-120.0607),'Visalia':(36.3302,-119.2921)},
'ps':{'Palm Springs':(33.8303,-116.5453),'Cathedral City':(33.7797,-116.4653),'Rancho Mirage':(33.7397,-116.4128),'Palm Desert':(33.7222,-116.3745),'Indian Wells':(33.7178,-116.3400),'La Quinta':(33.6634,-116.3100),'Indio':(33.7206,-116.2156)}}
KIND={'film':'theater','comedy':'comedy club','music':'venue','sports':'stadium','estate':'estate','family':'attraction','markets':'market','flea':'market','crafts':'venue'}
FIX={'Sutter Health Park':(38.5804,-121.5135),'Chukchansi Park':(36.7322,-119.7905)}
CAP={'sac':399,'fre':399,'ps':449}
TODAY='2026-12-28'; TO='2027-01-27'; MAX='2027-12-28'
CATS={'music','sports','comedy','film','crafts','flea','markets','estate','family'}
SPS={'football','volleyball','soccer','baseball','lacrosse','basketball','pickleball','hockey','other'}
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def clean(s): return s.replace('\u2014',', ').replace('\u2013','-').replace('--','-') if isinstance(s,str) else s
rep={}
for f in ['sac','fre','ps']:
    old=json.load(open(f+'_old.json')); new=json.load(open(f+'_new.json'))
    T=TOWNS[f]; venues=old['venues']; vmap={norm(v['name']):v for v in venues}
    newv=[]; ev=[]; keys=set()
    def key(e): return (norm(e['v'])[:12], e['d'], norm(e['n'])[:14])
    for e in old['events']:
        if (e.get('end') or e['d'])<TODAY or e['d']>MAX: continue
        if e.get('town') not in T: continue
        ev.append(e); keys.add(key(e))
    added=0; skipped=collections.Counter()
    for r in new:
        r={k:clean(v) for k,v in r.items()}
        if not all(r.get(k) for k in ['d','n','v','c','u','s']): skipped['missing']+=1; continue
        if not re.match(r'^\d{4}-\d{2}-\d{2}$',r['d']): skipped['date']+=1; continue
        if (r.get('end') or r['d'])<TODAY or r['d']>MAX: skipped['range']+=1; continue
        if r['c'] not in CATS: skipped['cat']+=1; continue
        if key(r) in keys: skipped['dup']+=1; continue
        v=vmap.get(norm(r['v']))
        if not v:
            town=r.get('town')
            if town not in T: skipped['town']+=1; print(f,'badtown',r['v'],town); continue
            lat,lng=FIX.get(r['v'],T[town])
            v={'name':r['v'],'url':r.get('venue_url') or r['u'],'kind':KIND.get(r['c'],'venue'),'town':town,'lat':lat,'lng':lng}
            venues.append(v); vmap[norm(r['v'])]=v; newv.append(r['v'])
        e={'id':slug(f"{v['name']}-{r['d']}-{r['n']}")[:120],'d':r['d']}
        if r.get('end') and r['end']>r['d']: e['end']=r['end']
        e['t']=r.get('t') or 'See listing'; e['n']=r['n']; e['v']=v['name']; e['c']=r['c']
        if r['c']=='sports': e['sp']=r.get('sp') if r.get('sp') in SPS else 'other'
        if r.get('p'): e['p']=str(r['p'])
        if r.get('desc'): e['desc']=r['desc'][:160]
        e['u']=r['u']; e['s']=r['s']; e['town']=v['town']; e['lat']=v['lat']; e['lng']=v['lng']
        ev.append(e); keys.add(key(e)); added+=1
    # dedupe ids
    seen=set(); out=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['n'])):
        if e['id'] in seen: continue
        seen.add(e['id']); out.append(e)
    # cap: drop farthest-out first
    if len(out)>CAP[f]:
        near=[e for e in out if e['d']<=TO]; far=[e for e in out if e['d']>TO]
        out=near+far[:max(0,CAP[f]-len(near))]; out=out[:CAP[f]]
    for e in out: assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None
    doc={'updatedAt':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'window':{'from':TODAY,'to':TO},'area':old['area'],'venues':venues,'events':out}
    s=json.dumps(doc,ensure_ascii=False)
    assert '\u2014' not in s and '--' not in s, f
    open(f+'_final.json','w').write(s)
    print(f,'old',len(old['events']),'final',len(out),'added',added,dict(skipped),'newvenues',len(newv),len(s)//1024,'KB')
    print('  cats',dict(collections.Counter(e['c'] for e in out)))
    print('  newv',newv)
