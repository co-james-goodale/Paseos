import json,re,datetime,collections
d=json.load(open('old.json'))
V={v['name']:v for v in d['venues']}
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
newv=[]
def addv(name,url,kind,town,lat,lng):
    if name not in V:
        v=dict(name=name,url=url,kind=kind,town=town,lat=lat,lng=lng); V[name]=v; d['venues'].append(v); newv.append(name)
addv('Wild Horse Pass Festival Grounds','https://www.thecraftmap.com/fair/16th-annual-arizona-balloon-classic-chandler-az','fairground','Chandler',33.3062,-111.8413)
AA='https://americanarenas.com/city/phoenix-events/concerts/january/'
SK='https://songkick.com/venues/1149166-arizona-financial-theatre'
new=[
('2027-01-02',None,'8:00 AM','Heritage District Farmers Market','Heritage District Gilbert','markets',None,None,'Saturday farmers market in the Heritage District at the University Building.','https://www.discovergilbert.com/events/heritage-district-farmers-market/','Discover Gilbert'),
('2027-01-09',None,'8:00 AM','Heritage District Farmers Market','Heritage District Gilbert','markets',None,None,'Saturday farmers market in the Heritage District at the University Building.','https://www.discovergilbert.com/events/heritage-district-farmers-market/','Discover Gilbert'),
('2027-01-23','2027-01-24','10:00 AM','Tempe Blooms','Mill Avenue, Tempe','family',None,None,'Downtown Tempe flower festival with a flower market, floral installations and live music.','https://www.downtowntempe.com/tempeblooms','Downtown Tempe'),
('2027-01-30',None,'10:00 AM','Scottsdale Book Festival','Scottsdale Civic Center','family',None,'Free','Free book festival with authors and readings at Scottsdale Civic Center.','https://www.experiencescottsdale.com/event/scottsdale-book-festival/374660/','Experience Scottsdale'),
('2027-01-15','2027-01-17','See listing','16th Annual Arizona Balloon Classic','Wild Horse Pass Festival Grounds','family',None,'$16 - $20','Hot air balloon festival with morning ascensions and evening glows.','https://www.thecraftmap.com/fair/16th-annual-arizona-balloon-classic-chandler-az','The Craft Map'),
('2027-01-01',None,'6:30 PM','Eternal','The Rebel Lounge','music',None,'From $26',None,AA,'American Arenas'),
('2027-01-05',None,'7:00 PM','Fred Wesley and The New JBs','Musical Instrument Museum','music',None,'From $94',None,AA,'American Arenas'),
('2027-01-07',None,'7:30 PM','Alice Howe & Freebo','Musical Instrument Museum','music',None,'From $71',None,AA,'American Arenas'),
('2027-01-07',None,'8:00 PM','93FEETOFSMOKE','The Rebel Lounge','music',None,'From $38',None,AA,'American Arenas'),
('2027-01-08',None,'7:30 PM','Al Jardine and The Pet Sounds Band','Musical Instrument Museum','music',None,'From $484',None,AA,'American Arenas'),
('2027-01-09',None,'7:30 PM','Al Jardine and The Pet Sounds Band','Musical Instrument Museum','music',None,'From $308',None,AA,'American Arenas'),
('2027-01-09',None,'8:00 PM','Chris Simpson (of Mineral)','The Rebel Lounge','music',None,'From $54',None,AA,'American Arenas'),
('2027-01-09',None,'8:00 PM','The Buena Vista Social Club','Crescent Ballroom','music',None,'From $71',None,AA,'American Arenas'),
('2027-01-10',None,'7:00 PM','Steve Turre','Musical Instrument Museum','music',None,'From $71',None,AA,'American Arenas'),
('2027-01-12',None,'7:00 PM','Diego Figueiredo','Musical Instrument Museum','music',None,'From $71',None,AA,'American Arenas'),
('2027-01-13',None,'7:00 PM','The Local Spirits','Musical Instrument Museum','music',None,'From $71',None,AA,'American Arenas'),
('2027-01-14',None,'7:00 PM','Tara Clerkin Trio','Music Hall at Valley Bar','music',None,'From $52',None,AA,'American Arenas'),
('2027-01-14',None,'7:30 PM','Rhonda Vincent And The Rage','Musical Instrument Museum','music',None,'From $88',None,AA,'American Arenas'),
('2027-01-15',None,'11:00 AM','Phoenix Symphony: Bruch and Mendelssohn with Rolf Haas','Symphony Hall','music',None,'From $68',None,AA,'American Arenas'),
('2027-01-15',None,'7:30 PM','Pablo Cruise','Musical Instrument Museum','music',None,'From $318',None,AA,'American Arenas'),
('2027-01-15',None,'9:00 PM','Seth David & Jason Leech','Walter Where?House','music',None,'From $50',None,AA,'American Arenas'),
('2027-01-16',None,'7:00 PM','After The Calm','Crescent Ballroom','music',None,'From $44',None,AA,'American Arenas'),
('2027-01-16',None,'7:00 PM','Paradise Blossom','Music Hall at Valley Bar','music',None,'From $40',None,AA,'American Arenas'),
('2027-01-16',None,'7:30 PM','Phoenix Symphony: Bruch and Mendelssohn with Rolf Haas','Symphony Hall','music',None,'From $68',None,AA,'American Arenas'),
('2027-01-20',None,'See listing','The Piano Guys','Arizona Financial Theatre','music',None,None,None,SK,'Songkick'),
('2027-02-05',None,'See listing','Polyphia','Arizona Financial Theatre','music',None,None,None,SK,'Songkick'),
('2027-02-13',None,'See listing','Yuridia','Arizona Financial Theatre','music',None,None,None,SK,'Songkick'),
]
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
ev=d['events']
keys={(e['v'],e['d'],norm(e['n'])) for e in ev}
added=[];skipped=[]
for (dt,end,t,n,v,c,sp,p,desc,u,s) in new:
    assert v in V,v
    nn=norm(n)
    dup=any(e['d']==dt and (nn in norm(e['n']) or norm(e['n']) in nn or (nn[:10]==norm(e['n'])[:10])) for e in ev)
    if dup: skipped.append((dt,n)); continue
    vv=V[v]
    e=dict(id=slug(f'{v}-{dt}-{n}'),d=dt,t=t,n=n,v=v,c=c,u=u,s=s,town=vv['town'],lat=vv['lat'],lng=vv['lng'])
    if end:e['end']=end
    if sp:e['sp']=sp
    if p:e['p']=p
    if desc:e['desc']=desc
    ev.append(e);added.append((dt,n))
today='2026-12-28'
before=len(ev)
ev=[e for e in ev if (e.get('end') or e['d'])>=today and e['d']<='2027-12-28']
# dedupe by id
seen=set();out=[]
for e in sorted(ev,key=lambda e:(e['d'],e['t'],e['n'])):
    k=(e['v'],e['d'],norm(e['n']),e['t'])
    if k in seen or e['id'] in {x['id'] for x in out}: continue
    seen.add(k);out.append(e)
for e in out:
    assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None
    for f in ('n','desc','p','t'):
        if f in e: e[f]=e[f].replace('\u2014',', ').replace('--',', ')
d['events']=out
d['window']={'from':today,'to':'2027-01-27'}
d['updatedAt']=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
json.dump(d,open('new.json','w'),ensure_ascii=False,separators=(',',':'))
print('added',len(added),added);print('skipped',skipped);print('newv',newv)
print('before prune',before,'final',len(out))
print(collections.Counter(e['c'] for e in out))
