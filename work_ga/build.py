import json,re,sys,collections,datetime
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
TODAY='2026-12-31'; TO='2027-01-30'
def build(cur,out,newv,newe):
    d=json.load(open(cur))
    vmap={v['name']:v for v in d['venues']}
    for v in newv:
        if v['name'] not in vmap: d['venues'].append(v); vmap[v['name']]=v
    keys={(e['v'],e['d'],e['n'].lower()) for e in d['events']}
    ids={e['id'] for e in d['events']}
    added=collections.Counter()
    for e in newe:
        v=vmap[e['v']]
        e.setdefault('town',v['town']); e.setdefault('lat',v['lat']); e.setdefault('lng',v['lng'])
        e['id']=slug(f"{e['v']}-{e['d']}-{e['n']}")
        k=(e['v'],e['d'],e['n'].lower())
        if k in keys or e['id'] in ids: print('dup',e['n']); continue
        keys.add(k); ids.add(e['id']); d['events'].append(e); added[e['c']]+=1
    before=len(d['events'])
    d['events']=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY]
    d['events'].sort(key=lambda e:(e['d'],e['n']))
    for e in d['events']:
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None, e
        assert re.fullmatch(r'[a-z0-9-]+',e['id']),e['id']
        for f in ('n','desc','p','t','v'):
            if f in e and ('\u2014' in e[f] or '--' in e[f]): print('DASH',e[f])
    d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    d['window']={'from':TODAY,'to':TO}
    assert len(d['events'])<400
    json.dump(d,open(out,'w'),ensure_ascii=False,separators=(',',':'))
    print(out,'added',dict(added),'dropped past',before-len(d['events']),'total',len(d['events']),collections.Counter(e['c'] for e in d['events']),'venues',len(d['venues']))
AE='AllEvents'
mv=[
 {"name":"Gold Bar Macon","url":"https://allevents.in/macon/2027-nye-celebration-at-gold-bar-macon/200031386763720","kind":"bar","town":"Macon","lat":32.8366,"lng":-83.6290},
 {"name":"International City Farmers Market","url":"https://allevents.in/warner-robins/international-city-farmers-market/200031270930734","kind":"market","town":"Warner Robins","lat":32.6130,"lng":-83.6242},
 {"name":"815 Russell Pkwy","url":"https://allevents.in/warner-robins/noon-years-eve/200031190850758","kind":"venue","town":"Warner Robins","lat":32.6130,"lng":-83.6242},
]
cen={'lat':32.8396,'lng':-83.6187}
me=[
 dict(d='2026-12-31',t='10:00 PM',n='2027 NYE Celebration at Gold Bar Macon',v='Gold Bar Macon',c='music',desc='New Year\'s Eve party on Cherry Street running from 10 PM to 1 AM.',u='https://allevents.in/macon/2027-nye-celebration-at-gold-bar-macon/200031386763720',s=AE),
 dict(d='2026-12-31',t='11:30 AM',n='Noon Years Eve Bash at Giggle Town',v='Giggle Town Macon',c='family',desc='Kid-friendly countdown to noon at the indoor play space on Riverside Drive.',u='https://allevents.in/macon/noon-years-eve-bash-at-giggle-town-macon/200031397347913',s=AE),
 dict(d='2026-12-31',t='11:00 AM',n='NOON Years Eve!',v='815 Russell Pkwy',c='family',desc='Daytime New Year\'s countdown for families on Russell Parkway.',u='https://allevents.in/warner-robins/noon-years-eve/200031190850758',s=AE),
 dict(d='2027-01-02',t='9:00 AM',n='International City Farmers Market',v='International City Farmers Market',c='markets',desc='Saturday morning farmers market in Warner Robins, 9 AM to 2 PM.',u='https://allevents.in/warner-robins/international-city-farmers-market/200031270930734',s=AE),
 dict(d='2027-01-15',t='10:00 PM',n='Pluto Live at the MAC',v='Macon Arts Center',c='music',p='USD 23 to 215',u='https://allevents.in/macon/pluto-performing-live-at-the-mac/100002008251019861',s=AE),
 dict(d='2027-01-15',end='2027-02-12',t='9:00 PM',n='Tres Hombres Live at 20\'s Pub',v="20's Pub",c='music',p='No cover',desc='ZZ Top tribute band playing Friday nights on Riverside Drive.',u='https://allevents.in/macon/tres-hombres-live-at-20s-pub/200031329749823',s=AE),
 dict(d='2027-02-06',t='10:00 AM',n='10th Annual Middle GA Lit Fest',v='900 N Houston Rd',c='family',u='https://allevents.in/warner-robins/10th-annual-middle-ga-lit-fest/200030059634312',s=AE),
 dict(d='2027-02-16',t='9:30 AM',n='Discovery Day: Valentine',v='Museum of Aviation',c='family',desc='Valentine themed morning program for young kids at the Museum of Aviation.',u='https://allevents.in/warner-robins/discovery-day-valentine/200031357186852',s=AE),
]
mj='https://www.ticketnews.com/2026/11/monster-jam-macon-tickets-on-sale-at-macon-centreplex/'
for dd,tt in [('2027-05-14','7:00 PM'),('2027-05-15','12:00 PM'),('2027-05-15','6:00 PM'),('2027-05-16','2:00 PM')]:
    me.append(dict(d=dd,t=tt,n=f'Monster Jam ({tt})',v='Macon Centreplex Coliseum',c='family',desc='Monster truck competition with racing and freestyle in the Coliseum.',u=mj,s='TicketNews'))
cv=[
 {"name":"Urban Air Columbus","url":"https://allevents.in/columbus/celebrate-new-years-eve-at-urban-air-columbus/200031404883634","kind":"family","town":"Columbus","lat":32.4610,"lng":-84.9877},
 {"name":"Callaway Gardens Country Store","url":"https://allevents.in/pine-mountain/new-years-day-hike-fdr/200031405982439","kind":"park","town":"Pine Mountain","lat":32.8646,"lng":-84.8541},
 {"name":"The Yard Columbus (1432 5th Ave)","url":"https://allevents.in/columbus/the-yard/200030834306622","kind":"venue","town":"Columbus","lat":32.4610,"lng":-84.9877},
 {"name":"Hollywood Connection","url":"https://allevents.in/columbus/jvhs-cca-champion-auto-show/200031361779655","kind":"venue","town":"Columbus","lat":32.4610,"lng":-84.9877},
]
ce=[
 dict(d='2026-12-31',t='11:00 AM',n='Celebrate NYE at Urban Air Columbus',v='Urban Air Columbus',c='family',desc='Daytime New Year\'s Eve celebration for kids at the trampoline park.',u='https://allevents.in/columbus/celebrate-new-years-eve-at-urban-air-columbus/200031404883634',s=AE),
 dict(d='2027-01-01',t='1:00 PM',n="New Year's Day Hike @ FDR!",v='Callaway Gardens Country Store',c='family',desc='Two hour New Year\'s Day group hike near FDR State Park.',u='https://allevents.in/pine-mountain/new-years-day-hike-fdr/200031405982439',s=AE),
 dict(d='2027-01-23',t='7:30 PM',n='The Greatest Love of All starring Belinda Davids',v='RiverCenter for the Performing Arts',c='music',desc='Whitney Houston tribute concert.',u='https://allevents.in/columbus/the-greatest-love-of-all-starring-belinda-davids-columbus-ga/200030442798215',s=AE),
 dict(d='2027-02-20',t='6:30 PM',n='The Yard Concert with AJ & The Zig Zags',v='The Yard Columbus (1432 5th Ave)',c='music',u='https://allevents.in/columbus/the-yard/200030834306622',s=AE),
 dict(d='2027-02-20',t='10:00 AM',n='Hand Warmer Workshop',v='3557 South Lumpkin Road',c='crafts',u='https://allevents.in/columbus/hand-warmer-workshop/200031290560507',s=AE),
 dict(d='2027-02-20',t='1:00 PM',n='Low N Clean Georgia 2',v='Columbus Convention & Trade Center',c='family',desc='Custom and lowrider car show.',u='https://allevents.in/columbus/low-n-clean-georgia-2/200031290168427',s=AE),
 dict(d='2027-02-27',t='8:00 AM',n='JVHS CCA Champion Auto Show',v='Hollywood Connection',c='family',u='https://allevents.in/columbus/jvhs-cca-champion-auto-show/200031361779655',s=AE),
 dict(d='2027-03-13',t='10:00 AM',n='ReptiMania Exotic Animals Expo',v='Columbus Convention & Trade Center',c='family',desc='Reptile and exotic animal expo in the North Hall.',u='https://allevents.in/columbus/reptimania-exotic-animals-expo/200031226553224',s=AE),
 dict(d='2027-03-20',t='11:00 AM',n="FiveOnPumpSeven's CarShow",v='Columbus Civic Center',c='family',u='https://civiccenter.columbusga.gov/Events-Tickets/Events/Event-Details/80660',s='Columbus Civic Center'),
]
build('macon_cur.json','macon_new.json',mv,me)
build('col_cur.json','col_new.json',cv,ce)
