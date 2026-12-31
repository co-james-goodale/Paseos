import json,re,datetime,collections
d=json.load(open('old.json'))
today='2026-12-31'
ev=[e for e in d['events'] if (e.get('end') or e['d'])>=today]
vk={v['name']:v for v in d['venues']}
estkind=[v['kind'] for v in d['venues'] if 'Estate' in v['name']][0]
W=(30.1658,-95.4613)
newv=[('Laura\'s Auctions (Conroe 77301)','https://www.estatesales.net/TX/Conroe/77301/5199696','The Woodlands',*W),
('J&M Estate Sales (Spring 77373)','https://www.estatesales.net/TX/Spring/77373/5201073','The Woodlands',*W),
('Caring Transitions (Magnolia 77354)','https://www.estatesales.net/TX/Magnolia/77354/5195694','The Woodlands',*W)]
added_v=[]
for n,u,t,la,ln in newv:
  if n not in vk:
    v={'name':n,'url':u,'kind':estkind,'town':t,'lat':la,'lng':ln}; d['venues'].append(v); vk[n]=v; added_v.append(n)
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
B='https://www.estatesales.net'
new=[
('Rainmaker Estate Sales (Brookshire 77423)','2027-01-02','2027-01-03','10:00 AM','Brookshire Estate Sale','/TX/Brookshire/77423/5199615','A two day estate sale in Brookshire west of Katy.'),
('Treasure Hunt Auction Co. (Houston 77043)','2027-01-02','2027-01-03','10:00 AM','Massive Media Sale and More','/TX/Houston/77043/5201241','A two day sale focused on media collections plus household goods.'),
("Laura's Auctions (Conroe 77301)",'2026-12-28','2027-01-03','See listing','French and English Antiques','/TX/Conroe/77301/5199696','An online auction of French and English antique furniture and decor closing January 3.'),
('J&M Estate Sales (Spring 77373)','2026-12-29','2027-01-03','See listing',"Collector's Paradise: Morgan Silver Dollars, Comics, Cards and Jewelry",'/TX/Spring/77373/5201073','An online sale of coins, comics, trading cards and jewelry closing January 3.'),
('Caring Transitions (Magnolia 77354)','2026-12-18','2027-01-04','See listing','Magnolia Online Estate Auction: Trend Manor Furniture, Fine Art and Decor','/TX/Magnolia/77354/5195694','An online estate auction of furniture, fine art and decor closing January 4.'),
]
keys={(e['v'],e['d'],e['n'].lower()) for e in ev}; ids={e['id'] for e in ev}
na=0
for v,ds,de,t,n,path,desc in new:
  if (v,ds,n.lower()) in keys: continue
  V=vk[v]; i=slug(f"{v} {ds} {n}")
  if i in ids: continue
  ev.append({'id':i,'d':ds,'end':de,'t':t,'n':n,'v':v,'c':'estate','desc':desc,'u':B+path,'s':'EstateSales.NET','town':V['town'],'lat':V['lat'],'lng':V['lng']}); na+=1
ev.sort(key=lambda e:(e['d'],e['n']))
assert len(ev)<450 and all('town' in e and 'lat' in e and 'lng' in e for e in ev)
assert not any(('\u2014' in str(e.get(k,'')) or '--' in str(e.get(k,''))) for e in ev for k in ('n','v','desc','t','p'))
out={'updatedAt':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),'window':{'from':'2026-12-31','to':'2027-01-30'},'area':d['area'],'venues':d['venues'],'events':ev}
json.dump(out,open('new.json','w'),ensure_ascii=False)
print(len(d['events']),'->',len(ev),'added',na,'newvenues',added_v)
print(collections.Counter(e['c'] for e in ev))
