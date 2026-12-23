import json,re,datetime
NOW=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
FROM='2026-12-23'; TO='2027-01-22'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return set(re.findall(r'[a-z0-9]+',s.lower()))-{'the','a','of','and','at','vs','with','s'}
def run(fin,fout,adds,newvenues,prices):
    d=json.load(open(fin)); n0=len(d['events'])
    vmap={v['name']:v for v in d['venues']}
    added_v=[]
    for v in newvenues:
        if v['name'] not in vmap: d['venues'].append(v); vmap[v['name']]=v; added_v.append(v['name'])
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=FROM]
    # prices
    for e in ev:
        k=(e['v'],e['d'])
        if k in prices and not e.get('p') and (prices[k][0] in e['n']): e['p']=prices[k][1]
    added=[]
    for a in adds:
        v=vmap[a['v']]
        dup=False
        for e in ev:
            if e['v']==a['v'] and e['d']==a['d']:
                A,B=norm(a['n']),norm(e['n'])
                if A&B and len(A&B)>=min(len(A),len(B))*0.5: dup=True;break
        if dup: continue
        e=dict(a); e['id']=slug(f"{a['v']}-{a['d']}-{a['n']}")
        e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
        if any(x['id']==e['id'] for x in ev): continue
        ev.append(e); added.append(e)
    ev.sort(key=lambda e:(e['d'],e['v']))
    assert len(ev)<450
    for e in ev: assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None and e['c'] in 'music sports comedy film crafts flea markets estate family'.split()
    txt=json.dumps(d)
    out={'updatedAt':NOW,'window':{'from':FROM,'to':TO},'area':d['area'],'venues':d['venues'],'events':ev}
    s=json.dumps(out,ensure_ascii=False)
    chk=json.dumps([{k:v for k,v in x.items() if k not in ('u','url')} for x in ev+d['venues']],ensure_ascii=False)
    assert '\u2014' not in chk and '--' not in chk, 'dash'
    json.dump(out,open(fout,'w'),ensure_ascii=False)
    import collections
    print(fout,'before',n0,'after',len(ev),'added',len(added),[ (e['d'],e['n']) for e in added],'newvenues',added_v)
    print(collections.Counter(e['c'] for e in ev))
AE='https://allevents.in/savannah'
sav_adds=[
 dict(d='2026-12-26',end='2026-12-31',t='10:00 AM',n='December Train Rides',v='Georgia State Railroad Museum',c='family',desc='Holiday week train rides at the historic railroad museum.',u=AE,s='AllEvents'),
 dict(d='2026-12-26',t='8:00 PM',n='Monkey Man: A Stones Band',v='Broughton Street Bowl and Brew',c='music',p='No cover',u=AE,s='AllEvents'),
 dict(d='2026-12-26',t='3:00 PM',n="Rockin' Scott & the Hot Shots",v="Moodright's",c='music',p='No cover',u=AE,s='AllEvents'),
 dict(d='2026-12-26',t='7:30 PM',n='Coastal Casino Rumble',v='VFW Post 660',c='sports',sp='other',desc='Live pro wrestling card at the VFW canteen.',u=AE,s='AllEvents'),
 dict(d='2026-12-31',t='10:00 PM',n='July Turner',v='Saddle Bags Savannah',c='music',u=AE,s='AllEvents'),
 dict(d='2026-12-31',t='10:00 PM',n="Frute at Bowl & Brew New Year's Eve",v='Broughton Street Bowl and Brew',c='music',p='Free',u=AE,s='AllEvents'),
 dict(d='2027-01-08',t='9:00 PM',n='LILAKK, The Hysterias & Beneath Trees',v='The Wormhole',c='music',u=AE,s='AllEvents'),
 dict(d='2027-01-12',t='7:00 PM',n='Backroads of the Americas',v='Unitarian Universalist Church Savannah',c='music',desc='A solo guitar program of music from across the Americas.',u=AE,s='AllEvents'),
 dict(d='2027-01-16',t='5:30 PM',n='Pull Out the Stops',v='First Presbyterian Church of Savannah',c='music',desc='An organ concert.',u=AE,s='AllEvents'),
 dict(d='2027-01-16',t='7:00 PM',n='The 8Tracks Post-Holiday Bash',v='VFW Post 660',c='music',u=AE,s='AllEvents'),
 dict(d='2027-01-18',t='3:00 PM',n='MLK Day Block Party 2027',v='Sey Hey Bar & Lounge',c='family',u=AE,s='AllEvents'),
]
D=dict(lat=32.0809,lng=-81.0912,town='Downtown')
sav_v=[dict(name='Georgia State Railroad Museum',url='https://www.chsgeorgia.org',kind='museum',town='Downtown',lat=32.0760,lng=-81.1003),
 dict(name="Moodright's",url=AE,kind='bar',**D),dict(name='VFW Post 660',url=AE,kind='venue',**D),
 dict(name='First Presbyterian Church of Savannah',url=AE,kind='church',**D),dict(name='Sey Hey Bar & Lounge',url=AE,kind='bar',**D)]
sav_p={('Enmarket Arena','2026-12-27'):('Ghost Pirates','$30'),('Enmarket Arena','2026-12-28'):('Ghost Pirates','$29'),('Enmarket Arena','2027-01-13'):('Ghost Pirates','$35'),('Enmarket Arena','2027-01-15'):('Ghost Pirates','$35'),('Enmarket Arena','2027-01-16'):('Ghost Pirates','$49'),('Enmarket Arena','2027-01-17'):('Ghost Pirates','$51'),('Enmarket Arena','2027-02-09'):('Ghost Pirates','$33')}
run('sav.json','sav_out.json',sav_adds,sav_v,sav_p)
ES='https://www.estatesales.net/SC/North-Augusta/29841/5196582'
aug_adds=[
 dict(d='2026-12-26',t='9:00 AM',n='Estate Sale: Even More Huge Than the Last',v='Estate Sale (North Augusta area)',c='estate',desc='Heritage Estate Sales one day sale in North Augusta.',u=ES,s='estatesales.net'),
 dict(d='2026-12-18',end='2026-12-30',t='See listing',n='Jones Creek Odyssey',v='Estate Sale (Evans area)',c='estate',desc='Caring Transitions estate auction in the Jones Creek area of Evans.',u='https://www.estatesales.net/GA/Evans/30809/5195415',s='estatesales.net'),
]
aug_p={('Miller Theater','2027-01-14'):('Augusta Symphony','$55')}
run('aug.json','aug_out.json',aug_adds,[],aug_p)
