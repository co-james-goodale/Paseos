import json,datetime,re
d=json.load(open('old.json'))
vn={v['name']:v for v in d['venues']}
print(vn['Town Center Park (Kingwood)'])
today='2026-12-27'; to='2027-01-26'
ev=[e for e in d['events'] if (e.get('end') or e['d'])>=today]
newv=[
 ('Wall 2 Wall Liquidations (Houston 77084)','https://www.estatesales.net/TX/Houston/77084/5198319','Katy',29.7858,-95.8245),
 ('Wall 2 Wall Liquidations (Spring 77386)','https://www.estatesales.net/TX/Spring/77386/5197860','The Woodlands',30.1658,-95.4613),
 ('Ll Auctions (Bacliff 77518)','https://www.estatesales.net/TX/Bacliff/77518/5198508','Kemah',29.5427,-95.0205),
 ('Privately Listed Sale (Spring 77388)','https://www.estatesales.net/TX/Spring/77388/5198655','The Woodlands',30.1658,-95.4613),
 ('Elite Estate Sales (Kingwood 77339)','https://www.estatesales.net/TX/Kingwood/77339/5198568','The Woodlands',30.1658,-95.4613),
]
for n,u,t,la,ln in newv:
  if n not in vn:
    v={'name':n,'url':u,'kind':'estate sale company','town':t,'lat':la,'lng':ln}; d['venues'].append(v); vn[n]=v
B='https://www.estatesales.net/TX/'
adds=[
 ('2026-12-26','2026-12-27','10:00 AM','Giant Sale: Over 1,000 LPs, Rare Movie Posters, CDs, Jewelry and Art','Treasure Hunt Auction Co. (Houston 77043)',B+'Houston/77043/5198379','Record collectors can dig through more than a thousand LPs plus movie posters, CDs, jewelry and art.'),
 ('2026-12-26','2026-12-29','10:45 AM','The Christmas After Party Super Savings Blowout','Mike & Clark Estate Liquidators',B+'Stafford/77477/5198631','A post holiday estate liquidation in Stafford with markdowns on household goods and decor.'),
 ('2026-12-24','2026-12-29','See listing',"Well-Known Collector's Liquidation",'Wall 2 Wall Liquidations (Houston 77084)',B+'Houston/77084/5198319','An online liquidation of a longtime collector\'s holdings, closing the evening of December 29.'),
 ('2026-12-23','2026-12-29','See listing','End of Year Online Sale in Spring','Wall 2 Wall Liquidations (Spring 77386)',B+'Spring/77386/5197860','A year end online estate sale with items located in Spring, closing December 29.'),
 ('2026-12-03','2026-12-30','See listing','Caring Transitions Boutique: A Buy It Now Event','Caring Transitions (Stafford 77477)',B+'Stafford/77477/5181051','A month long buy it now online boutique of estate items, wrapping up at the end of December.'),
 ('2026-12-23','2026-12-30','See listing','Multi Consignment Auction','Ll Auctions (Bacliff 77518)',B+'Bacliff/77518/5198508','An online multi consignor auction based in Bacliff near Kemah, closing December 30.'),
 ('2026-12-25','2026-12-30','See listing','End of Year Estate Auction: Part 2','Summit Auction Galleries (Houston 77043)',B+'Houston/77043/5198643','The second installment of an online year end estate auction, closing December 30.'),
 ('2027-01-02',None,'8:00 AM','One Day Only Family Estate Sale','Privately Listed Sale (Spring 77388)',B+'Spring/77388/5198655','A single day family estate sale in Spring.'),
 ('2027-01-02','2027-01-03','10:00 AM','Kingwood Estate Sale','Elite Estate Sales (Kingwood 77339)',B+'Kingwood/77339/5198568','A two day in person estate sale in Kingwood to start the new year.'),
]
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
keys={(e['v'],e['d'],e['n'].lower()) for e in ev}
ids={e['id'] for e in ev}
n_add=0
for dd,end,t,n,v,u,desc in adds:
  if (v,dd,n.lower()) in keys: continue
  V=vn[v]; i=slug(v+'-'+dd+'-'+n)[:120]
  if i in ids: continue
  e={'id':i,'d':dd,'t':t,'n':n,'v':v,'c':'estate','desc':desc,'u':u,'s':'EstateSales.NET','town':V['town'],'lat':V['lat'],'lng':V['lng']}
  if end: e['end']=end
  assert len(desc)<=160 and '--' not in desc
  ev.append(e); n_add+=1
ev.sort(key=lambda e:(e['d'],e['n']))
assert all(k in e for e in ev for k in ('town','lat','lng'))
assert len(ev)<450
for e in ev:
  for k,val in e.items():
    if isinstance(val,str) and k!='u': assert '\u2014' not in val and '--' not in val, e['id']
d['events']=ev; d['window']={'from':today,'to':to}
d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
json.dump(d,open('new.json','w'),ensure_ascii=False)
import collections
print(n_add,len(ev),collections.Counter(e['c'] for e in ev))
