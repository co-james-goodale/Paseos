import json,re,datetime
TODAY='2026-12-26'; TO='2027-01-25'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
AA_C='https://americanarenas.com/city/charlotte-events/concerts/january/'
AA_S='https://americanarenas.com/city/charlotte-events/shows/january/'
MS='https://marketspread.com/market/24754/charlotte-regional-farmers-market/'
clt_new_venues=[
 {"name":"The Barrel Room at Triple C Brewing","url":"https://www.triplecbrewing.com","kind":"brewery","town":"South End","lat":35.212,"lng":-80.859},
 {"name":"Park Expo and Convention Center","url":"https://www.parkexpo.com","kind":"expo","town":"Plaza Midwood","lat":35.221,"lng":-80.81},
]
def E(d,t,n,v,c,u,s,**kw):
    e=dict(d=d,t=t,n=n,v=v,c=c,u=u,s=s); e.update(kw); return e
clt_add=[
 E('2026-12-30','9:00 AM','The Last Estate Sale of the Year! Blow Out Deals!','Estate sale, West Charlotte','estate','https://www.estatesales.net/NC/Charlotte','estatesales.net',end='2026-12-31',desc='Two-day estate sale by My Estate To Liquidate in the 28208 area, open 9am to 4pm.'),
 *[E(x,'8:00 AM','Charlotte Regional Farmers Market','Charlotte Regional Farmers Market','markets',MS,'Marketspread') for x in ['2026-12-30','2026-12-31','2027-01-06','2027-01-07']],
 E('2027-01-07','7:00 PM','Jazzy Blu','Middle C Jazz Club','music',AA_C,'American Arenas'),
 E('2027-01-08','6:00 PM','Java Band','Middle C Jazz Club','music',AA_C,'American Arenas'),
 E('2027-01-09','6:00 PM','Coconut Groove plays Steely Dan','Middle C Jazz Club','music',AA_S,'American Arenas'),
 E('2027-01-09','8:30 PM','Coconut Groove plays Steely Dan (late set)','Middle C Jazz Club','music',AA_S,'American Arenas'),
 E('2027-01-10','6:00 PM','Cara Watson','Middle C Jazz Club','music',AA_C,'American Arenas'),
 E('2027-01-13','7:00 PM','Chicago Rewired: A Tribute to Chicago','Middle C Jazz Club','music',AA_S,'American Arenas'),
 E('2027-01-14','7:00 PM','Just Fine: Mary J. Blige Tribute Band','Middle C Jazz Club','music',AA_S,'American Arenas'),
 E('2027-01-08','9:00 PM','Little Mountain Kart Club','Snug Harbor','music',AA_C,'American Arenas'),
 E('2027-01-09','8:00 PM','Shoegaze Fest','Snug Harbor','music',AA_S,'American Arenas'),
 E('2027-01-09','7:30 PM',"It's Snakes",'The Evening Muse','music',AA_C,'American Arenas'),
 E('2027-01-10','7:30 PM','Billy Martin','The Evening Muse','music',AA_C,'American Arenas'),
 E('2027-01-11','7:30 PM','Find Your Muse Open Mic','The Evening Muse','music',AA_S,'American Arenas'),
 E('2027-01-14','7:30 PM','David Childers','The Evening Muse','music',AA_C,'American Arenas'),
 E('2027-01-09','10:00 PM','Madgrrl','Blackbox Theater','music',AA_C,'American Arenas'),
 E('2027-01-08','8:30 PM','Shot Thru The Heart: The Bon Jovi Experience',"Amos' Southend",'music',AA_S,'American Arenas'),
 E('2027-01-09','8:30 PM','Beach Floyd: Tribute to Pink Floyd',"Amos' Southend",'music',AA_S,'American Arenas'),
 E('2027-01-15','8:00 PM','Tan and Sober Gentlemen with Cody Gentry and The Buffalo',"Amos' Southend",'music',AA_C,'American Arenas'),
 E('2027-01-16','8:30 PM','Landslide: A Tribute to Fleetwood Mac',"Amos' Southend",'music',AA_S,'American Arenas'),
 E('2027-02-05','See listing','Dead Letter Office',"Amos' Southend",'music','https://songkick.com/venues/1379-amos-southend','Songkick Charlotte'),
 E('2027-02-20','See listing','J Roddy Walston & the Business',"Amos' Southend",'music','https://songkick.com/venues/1379-amos-southend','Songkick Charlotte'),
 E('2027-01-16','9:30 PM','Kawaii Rave','The Underground','music',AA_S,'American Arenas'),
 E('2027-01-15','8:00 PM',"Back To The 80's Dance Party (Tap Room)",'Neighborhood Theatre','music',AA_S,'American Arenas'),
 E('2027-01-08','6:30 PM','Candlelight: Tribute to Taylor Swift','The Barrel Room at Triple C Brewing','music',AA_S,'American Arenas'),
 E('2027-01-08','8:45 PM','Candlelight: Tribute to Taylor Swift (late show)','The Barrel Room at Triple C Brewing','music',AA_S,'American Arenas'),
 E('2027-01-15','6:30 PM','Candlelight: Tribute to Coldplay & Imagine Dragons','The Barrel Room at Triple C Brewing','music',AA_S,'American Arenas'),
 E('2027-01-15','8:45 PM','Candlelight: Tribute to Coldplay & Imagine Dragons (late show)','The Barrel Room at Triple C Brewing','music',AA_S,'American Arenas'),
 E('2027-04-22','See listing','Ella Langley: The Dandelion Tour','Spectrum Center','music','https://www.wbtv.com/2026/12/04/country-music-superstar-ella-langley-make-charlotte-stop-concert-tour-heres-when/','WBTV',desc='Country star Ella Langley brings her tour to Charlotte with Flatland Calvary and Madeline Edward.'),
 E('2027-02-27','9:00 AM','Charlotte Card Show','Park Expo and Convention Center','flea','https://www.fairsandfestivals.net/events/details/2027-charlotte-card-show','FairsAndFestivals.net',end='2027-02-28',desc='Sports cards, memorabilia, toys, NASCAR collectibles and other vintage and new hobby items.'),
]
avl_add=[
 E('2027-01-27','8:00 PM','That 1 Guy','The Grey Eagle','music','https://americanarenas.com/city/asheville-events/concerts/january/','American Arenas'),
]
def run(old,out,area,add,newv,cap):
    d=json.load(open(old)); n0=len(d['events'])
    venues=d['venues']; names={v['name'] for v in venues}
    for v in newv:
        if v['name'] not in names: venues.append(v); names.add(v['name'])
    vmap={v['name']:v for v in venues}
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY]
    keys={(e['v'],e['d'],norm(e['n'])) for e in ev}
    vd={(e['v'],e['d']) for e in ev}
    added=[]
    for e in add:
        k=(e['v'],e['d'],norm(e['n']))
        if k in keys: continue
        if e['d']<TODAY: continue
        v=vmap[e['v']]; e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
        e['id']=slug(e['v']+'-'+e['d']+'-'+e['n'])
        ev.append(e); keys.add(k); added.append(e)
    ids=set()
    for e in ev:
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None, e
        assert e['id'] not in ids, e['id']; ids.add(e['id'])
        for k,val in e.items():
            if isinstance(val,str): assert '\u2014' not in val and '--' not in val.replace('://',''), (k,val)
    ev.sort(key=lambda e:(e['d'],e['v'],e['n']))
    assert len(ev)<cap and len(ev)>=n0/2
    doc=dict(updatedAt=now,window={'from':TODAY,'to':TO},area=area,venues=venues,events=ev)
    json.dump(doc,open(out,'w'),ensure_ascii=False)
    from collections import Counter
    print(out,n0,'->',len(ev),'added',len(added),dict(Counter(e['c'] for e in ev)),'venues',len(venues))
    for e in added: print('  +',e['d'],e['v'],e['n'])
run('clt_old.json','clt_new.json','Charlotte, NC',clt_add,clt_new_venues,450)
run('avl_old.json','avl_new.json','Asheville, NC',avl_add,[],400)
