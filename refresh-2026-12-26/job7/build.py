import json,re,datetime,sys
d=json.load(open(sys.argv[1]))
T='2026-12-26'
ev=d['events']
def keep(e): return (e.get('end') or e['d'])>=T
before=len(ev); ev=[e for e in ev if keep(e)]; dropped=before-len(ev)
byv={}
for e in ev: byv.setdefault(e['v'],e)
def loc(v):
    e=byv[v]; return dict(town=e['town'],lat=e['lat'],lng=e['lng'])
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
for e in ev:
    if e['v']=='High Point Theatre' and 'Crabb' in e['n'] and e['t']=='See listing':
        e['t']='7:00 PM'; e['u']='https://concertfix.com/concerts/high-point-nc'; e['s']='ConcertFix'
new=[]
def add(v,d_,n,c,t,u,s,end=None,desc=None,l=None):
    e=dict(id=slug(f'{v}-{d_}-{n}'),d=d_,t=t,n=n,v=v,c=c,u=u,s=s)
    if end: e['end']=end
    if desc: e['desc']=desc
    e.update(l or loc(v)); new.append(e)
add('Hangar 1819','2027-01-08','Blade Rave: A Vampire Themed Rave','music','9:00 PM','https://americanarenas.com/city/greensboro-events/january/','American Arenas')
add('Piedmont Triad Farmers Market','2027-01-01','Piedmont Triad Farmers Market (2027 Season)','markets','7:00 AM','https://marketspread.com/market/9399/piedmont-triad-farmers-market/events/99264/','MarketSpread',end='2027-12-31',desc='Daily farmers market at the state-run Colfax market, open 7 AM to 6 PM.')
add('Estate sale: Winston-Salem','2027-01-08','Winston-Salem Moving Sale','estate','10:00 AM','https://www.estatesales.net/NC/Winston-Salem/27106/5197458','EstateSales.net',end='2027-01-09',desc='Moving sale run by Dogwood Estate Sales of North Carolina, 10 AM to 3 PM.')
add('Estate sale: High Point','2027-01-08','Tools and More Estate Sale (Randleman)','estate','9:00 AM','https://www.estatesales.net/NC/Randleman/27317/5156037','EstateSales.net',end='2027-01-10',desc='Blue Horseshoe Estate Sales tools sale in Randleman, 9 AM to 4 PM.')
add('Estate sale: Burlington','2027-01-09','Trading Card Auction at Jets Card Shop (Gibsonville)','estate','10:00 AM','https://www.estatesales.net/NC/Gibsonville/27249/5190735','EstateSales.net',l=dict(town='Burlington',lat=36.0957,lng=-79.4378),desc='Ledbetter Auctions trading card auction in Gibsonville.')
for dd,n in [('2027-02-18','Rioult: Ravel Dances'),('2027-04-22','Stanley Clarke Band'),('2027-05-08','Eliane Elias')]:
    add('High Point Theatre',dd,n,'music','7:30 PM','https://concertfix.com/concerts/high-point-nc','ConcertFix')
new[5]['c']='film'  # Rioult is a dance company; keep as stage
keys={(e['v'],e['d'],e['n'].lower()) for e in ev}; ids={e['id'] for e in ev}
added=[]
for e in new:
    if (e['v'],e['d'],e['n'].lower()) in keys or e['id'] in ids: continue
    ev.append(e); added.append(e['id'])
vn={v['name'] for v in d['venues']}
if 'Estate sale: Burlington' not in vn and not any(e['v']=='Estate sale: Burlington' for e in ev if e['id'] not in added):
    pass
ev.sort(key=lambda e:(e['d'],e['t'],e['n']))
assert len(ev)<450
for e in ev: assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None
txt=json.dumps(d)
assert '\u2014' not in txt and '--' not in json.dumps([e.get('desc','')+e['n'] for e in ev])
d['events']=ev
d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
d['window']={'from':T,'to':'2027-01-25'}
d['area']='Greensboro, NC'
json.dump(d,open(sys.argv[2],'w'),ensure_ascii=False)
from collections import Counter
print('dropped',dropped,'added',added,'total',len(ev)); print(Counter(e['c'] for e in ev))
