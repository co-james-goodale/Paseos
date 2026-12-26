import json,re,datetime,sys
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
FROM,TO='2026-12-26','2027-01-25'
jobs={
 'wpb':[
  dict(venue=dict(name='Antiqueboca (Delray Beach 33446)',url='https://www.estatesales.net/FL/Delray-Beach/33446/5198595',kind='estate sale',town='Delray Beach',lat=26.4615,lng=-80.0728),
       ev=dict(d='2026-12-26',t='11:00 AM',n='Delray Beach Clearance Estate Sale',c='estate',desc='One day clearance estate sale in Delray Beach, 11am to 3pm.',u='https://www.estatesales.net/FL/Delray-Beach/33446/5198595',s='EstateSales.net')),
  dict(venue=dict(name='A Haute Mess (Boynton Beach 33437)',url='https://www.estatesales.net/FL/Boynton-Beach/33437/5198040',kind='estate sale',town='Delray Beach',lat=26.4615,lng=-80.0728),
       ev=dict(d='2027-01-08',t='9:00 AM',n='The Well Traveled Estate',c='estate',desc='Estate sale in Boynton Beach presented by A Haute Mess, 9am to 2pm.',u='https://www.estatesales.net/FL/Boynton-Beach/33437/5198040',s='EstateSales.net')),
 ],
 'orl':[
  dict(venue=dict(name='Be Our Guest Estate Sales (Orlando 32803)',url='https://www.estatesales.net/FL/Orlando/32803/5197929',kind='estate sale',town='Orlando',lat=28.5384,lng=-81.3789),
       ev=dict(d='2026-12-26',t='9:00 AM',n='Disney Monorail Collection and More Estate Sale',c='estate',desc='Morning estate sale featuring a Disney monorail collection, 9am to noon.',u='https://www.estatesales.net/FL/Orlando/32803/5197929',s='EstateSales.net')),
  dict(venue=dict(name='World City Auctions (Winter Park 32792)',url='https://www.estatesales.net/FL/Winter-Park/32792/5198340',kind='estate sale',town='Winter Park',lat=28.5999,lng=-81.3392),
       ev=dict(d='2026-12-27',t='10:00 PM',n='Vinyl Record Auction',c='estate',desc='Vinyl record auction listed by World City Auctions in Winter Park.',u='https://www.estatesales.net/FL/Winter-Park/32792/5198340',s='EstateSales.net')),
 ]}
for k,area in [('wpb','Palm Beach, FL'),('orl','Orlando, FL')]:
    d=json.load(open(f'{k}_old.json')); old=len(d['events'])
    venues={v['name']:v for v in d['venues']}
    ev=[e for e in d['events'] if max(e['d'],e.get('end') or '')>=FROM and e['d']<='2027-12-26']
    keys={(e['v'],e['d'],e['n'].lower()) for e in ev}; ids={e['id'] for e in ev}
    added=[]
    for it in jobs[k]:
        v=it['venue']
        if v['name'] not in venues: d['venues'].append(v); venues[v['name']]=v
        e=dict(it['ev']); vv=venues[v['name']]
        e.update(v=vv['name'],town=vv['town'],lat=vv['lat'],lng=vv['lng'])
        e['id']=slug(f"{vv['name']}-{e['d']}-{e['n']}")
        if (e['v'],e['d'],e['n'].lower()) in keys or e['id'] in ids: continue
        ev.append(e); added.append(e['n'])
    for e in ev:
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None, e
        for f in ('n','desc'):
            if f in e: e[f]=e[f].replace('\u2014',', ').replace('--','-')
    ev.sort(key=lambda e:(e['d'],e['t'],e['n']))
    assert len(ev)<450 and len(ev)>=old/2
    out=dict(updatedAt=now,window={'from':FROM,'to':TO},area=area,venues=d['venues'],events=ev)
    json.dump(out,open(f'{k}_new.json','w'),ensure_ascii=False)
    import collections
    print(k,old,'->',len(ev),'added',added,dict(collections.Counter(e['c'] for e in ev)))
