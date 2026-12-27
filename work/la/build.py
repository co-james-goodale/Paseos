import json,re,datetime,collections
d=json.load(open('la_old.json'))
TODAY='2026-12-27'; TO='2027-01-26'
V={v['name']:v for v in d['venues']}
def addv(name,url,kind,town,lat,lng):
    if name not in V:
        v=dict(name=name,url=url,kind=kind,town=town,lat=lat,lng=lng); V[name]=v; d['venues'].append(v); NEWV.append(name)
NEWV=[]
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
new=[]
def ev(dt,t,n,v,c,u,s,sp=None,p=None,desc=None,end=None):
    ve=V[v]; e=dict(id=slug(f"{v}-{dt}-{n}"),d=dt,t=t,n=n,v=v,c=c,u=u,s=s,town=ve['town'],lat=ve['lat'],lng=ve['lng'])
    if end:e['end']=end
    if sp:e['sp']=sp
    if p:e['p']=p
    if desc:e['desc']=desc
    new.append(e)
SK='Songkick'
ev('2027-01-24','See listing','Los Angeles Philharmonic: Uchida and Salonen','Walt Disney Concert Hall','music','https://tickets.songkick.com/concerts/43110017-los-angeles-philharmonic-at-walt-disney-concert-hall',SK,desc='Mitsuko Uchida plays Ravel\'s Piano Concerto in G alongside Berlioz\'s Symphonie fantastique.')
ev('2027-01-23','See listing','Birdman, Master P, Juvenile and more','Intuit Dome','music','https://songkick.com/concerts/43547999-birdman-at-intuit-dome',SK)
ev('2027-01-20','See listing','Kool Keith with Awol One and The Vincenzos','Whisky a Go Go','music','https://songkick.com/concerts/43398304-kool-keith-at-whisky-a-go-go',SK)
ev('2027-01-25','See listing','Eric McFadden','The Mint','music','https://songkick.com/concerts/43588965-eric-mcfadden-at-mint',SK)
ev('2027-01-29','See listing','The Cold Stares with Angela Petrilli and The Players','The Mint','music','https://songkick.com/concerts/43501277-cold-stares-at-mint',SK)
ev('2027-01-31','See listing','Silversun Pickups','Bob Baker Marionette Theater','music','https://songkick.com/concerts/43581703-silversun-pickups-at-bob-baker-marionette-theater',SK)
addv('The Venice West','','club','Venice',33.9850,-118.4695)
ev('2027-01-28','8:00 PM','Satsang','The Venice West','music','https://www.songkick.com/concerts/43542841-satsang-at-venice-west',SK,p='US $30.00 to US $110.00')
FD='https://fantasydata.com/ncaa-basketball/ucla-bruins-schedule'
for dt,opp in [('2027-01-16','Washington'),('2027-01-19','Wisconsin'),('2027-01-26','Michigan')]:
    ev(dt,'See listing',f"UCLA Bruins Men's Basketball vs. {opp}",'Pauley Pavilion','sports',FD,'FantasyData',sp='basketball')
# weekly markets
def dates(start,wd):
    x=datetime.date.fromisoformat(start); out=[]
    while x.isoformat()<=TO:
        if x.weekday()==wd: out.append(x.isoformat())
        x+=datetime.timedelta(days=1)
    return out
DL='https://www.discoverlosangeles.com/things-to-do/los-angeles-farmers-markets'
addv('Hollywood Farmers Market','https://hollywoodpartnership.com/do/hollywood-farmers-market','market','Hollywood',34.0995,-118.3297)
for dt in dates(TODAY,6):
    ev(dt,'8:00 AM','Hollywood Farmers Market','Hollywood Farmers Market','markets','https://hollywoodpartnership.com/do/hollywood-farmers-market','Hollywood Partnership',desc='Big Sunday farmers market at Ivar and Selma with produce, prepared food and local vendors, rain or shine.')
for wd in (2,5):
    for dt in dates(TODAY,wd):
        ev(dt,'8:00 AM','Downtown Santa Monica Farmers Market','Downtown Santa Monica Farmers Market','markets',DL,'Discover Los Angeles',desc='Long-running Arizona Avenue farmers market popular with chefs, open 8am to 1pm.')
for dt in dates(TODAY,6):
    ev(dt,'10:00 AM','Melrose Trading Post','Melrose Trading Post','flea','https://melrosetradingpost.org','Melrose Trading Post',desc='Weekly Sunday vintage and artisan market at Fairfax High School with live music.')
# estate sales
ES='estatesales.net'
addv('Sherman Oaks Estate Sale (13935 Chandler Blvd)','https://www.estatesales.net/CA/Sherman-Oaks/91401/5198877','estate sale','Universal City',34.1808,-118.4310)
ev('2026-12-27','12:00 PM','Grete Jalk Danish Teak and Mid-Century Furniture Sale','Sherman Oaks Estate Sale (13935 Chandler Blvd)','estate','https://www.estatesales.net/CA/Sherman-Oaks/91401/5198877',ES,end='2026-12-30')
addv('Long Beach Warehouse Sale (Long Beach 90804)','https://www.estatesales.net/CA/Long-Beach/90804/5199084','estate sale','Long Beach',33.7701,-118.1937)
ev('2026-12-29','9:00 AM','Long Beach Warehouse Sale: Final 2 Days','Long Beach Warehouse Sale (Long Beach 90804)','estate','https://www.estatesales.net/CA/Long-Beach/90804/5199084',ES,end='2026-12-30')
addv('Van Nuys Gallery Sale (16884 Stagg St)','https://www.estatesales.net/CA/Van-Nuys/91406/5196747','estate sale','Universal City',34.1808,-118.4950)
ev('2026-12-27','10:00 AM','Asian-Inspired Artisan Gallery Closeout','Van Nuys Gallery Sale (16884 Stagg St)','estate','https://www.estatesales.net/CA/Van-Nuys/91406/5196747',ES)

# merge
def key(e): return (e['v'].lower(), e['d'], re.sub(r'[^a-z0-9]','',e['n'].lower()))
old=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY]
# drop cancelled? none known
keys={key(e) for e in old}; ids={e['id'] for e in old}
# also skip same venue+date+name core for markets
added=[]
for e in new:
    if key(e) in keys or e['id'] in ids: continue
    if any(o['v']==e['v'] and o['d']==e['d'] and o['c']==e['c'] and e['c'] in('markets','flea','estate') for o in old): continue
    old.append(e); keys.add(key(e)); ids.add(e['id']); added.append(e)
old.sort(key=lambda e:(e['d'],e['t'],e['n']))
assert len(old)<450
for e in old:
    assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None
    for f in ('n','desc','p'):
        if f in e: assert '\u2014' not in e[f] and '--' not in e[f]
d['events']=old
d['updatedAt']=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
d['window']={'from':TODAY,'to':TO}
json.dump(d,open('/home/claude/paseos/out/city-los-angeles-ca.json','w'),ensure_ascii=False)
print(len(old),'added',len(added),'newvenues',NEWV)
print(collections.Counter(e['c'] for e in added))
print(collections.Counter(e['c'] for e in old))
