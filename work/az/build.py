import json,re,datetime
TODAY='2026-12-27'; TO='2027-01-26'
now=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def run(name,area,new_venues,new_events,cap):
    d=json.load(open(f'{name}_orig.json'))
    vmap={v['name']:v for v in d['venues']}
    for v in new_venues:
        if v['name'] not in vmap: d['venues'].append(v); vmap[v['name']]=v
    keep=[e for e in d['events'] if e['d']>=TODAY or e.get('end','')>=TODAY]
    keys={(norm(e['v']),e['d'],norm(e['n'])) for e in keep}
    added=0
    for e in new_events:
        v=vmap[e['v']]
        e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
        e['id']=slug(f"{e['v']}-{e['d']}-{e['n']}")
        k=(norm(e['v']),e['d'],norm(e['n']))
        if k in keys: continue
        # fuzzy: same venue+date and name overlap
        if any(norm(x['v'])==k[0] and x['d']==e['d'] and (k[2][:10] in norm(x['n']) or norm(x['n'])[:10] in k[2]) for x in keep): continue
        keys.add(k); keep.append(e); added+=1
    ids=set();out=[]
    for e in sorted(keep,key=lambda e:(e['d'],e['n'])):
        if e['id'] in ids: e['id']+= '-2'
        ids.add(e['id']); out.append(e)
        assert all(k in e for k in ('town','lat','lng'))
        for f in ('n','desc','p'):
            if f in e: assert '\u2014' not in e[f] and '--' not in e[f], e
    out=out[:cap]
    doc={'updatedAt':now,'window':{'from':TODAY,'to':TO},'area':area,'venues':d['venues'],'events':out}
    json.dump(doc,open(f'{name}_out.json','w'),ensure_ascii=False)
    print(name,'orig',len(d['events']),'kept',len(keep)-added,'added',added,'final',len(out))
ES='https://www.estatesales.net/AZ/Tucson'
AAS='https://americanarenas.com/city/tucson-events/shows/january/'
AAC='https://americanarenas.com/city/tucson-events/comedy/'
OV='https://orovalleyaz.gov/Community/Things-to-Do/Farmers-Market'
tv=[{'name':'Estate sale (85614)','url':'https://www.estatesales.net/AZ/Green-Valley/85614/5198871','kind':'estate sale','town':'Sahuarita','lat':31.8543,'lng':-110.9937},
    {'name':'Steam Pump Ranch','url':OV,'kind':'historic ranch','town':'Oro Valley','lat':32.4127,'lng':-110.9741},
    {'name':'5320 E Bellevue St','url':AAS,'kind':'event space','town':'University','lat':32.2319,'lng':-110.9501}]
te=[
 dict(d='2026-12-27',end='2027-01-03',t='See listing',n='Artiques Auctions New Year Auction 2027',v='Estate sale (85718)',c='estate',desc='Online estate auction from Artiques Auctions, bidding ends Sunday January 3 at noon.',u='https://www.estatesales.net/AZ/Tucson/85718/5197119',s='EstateSales.net'),
 dict(d='2026-12-27',end='2027-01-03',t='See listing',n='Antique Furniture, Pottery, Laura Burch, Patio, Art',v='Estate sale (85614)',c='estate',desc='Bertha and the Babes estate sale in Green Valley with antique furniture, pottery and art.',u='https://www.estatesales.net/AZ/Green-Valley/85614/5198871',s='EstateSales.net'),
 dict(d='2026-12-27',end='2027-01-03',t='See listing',n='Bertha and the Babes: Musical Instruments, Mobility Scooter, Tools',v='Estate sale (85711)',c='estate',desc='Estate sale with musical instruments, tools and a mobility scooter, ending January 3.',u='https://www.estatesales.net/AZ/Tucson/85711/5198886',s='EstateSales.net'),
 dict(d='2026-12-27',end='2026-12-28',t='See listing',n='A Toast to Treasures Online Auction',v='Estate sale (85713)',c='estate',desc='Caring Transitions online auction ending Monday December 28, pickup Thursday December 31.',u='https://www.estatesales.net/AZ/Tucson/85713/5198028',s='EstateSales.net'),
 dict(d='2026-12-27',end='2026-12-28',t='See listing',n='Vintage Rock Albums Online Auction',v='Estate sale (85713)',c='estate',desc='Caring Transitions online auction of vintage rock records ending Monday December 28.',u='https://www.estatesales.net/AZ/Tucson/85713/5198052',s='EstateSales.net'),
 dict(d='2027-01-24',t='7:00 PM',n='Extreme Dwarfanators Wrestling',v='5320 E Bellevue St',c='sports',sp='other',u=AAS,s='American Arenas'),
 dict(d='2027-01-09',t='9:00 AM',n='Second Saturdays at Steam Pump Ranch',v='Steam Pump Ranch',c='family',p='Free',desc='Free monthly gathering with live music, historic tours and local shopping at the ranch.',u='https://www.orovalleyaz.gov/Government/Departments/Parks-and-Recreation/Events/Second-Saturdays-at-Steam-Pump-Ranch',s='Town of Oro Valley'),
 dict(d='2027-03-18',t='7:00 PM',n='Peter Antoniou',v='Rialto Theatre',c='comedy',p='From $61',u=AAC,s='American Arenas'),
 dict(d='2027-03-19',t='7:00 PM',n='Jessica Kirson',v='Rialto Theatre',c='comedy',p='From $48',u=AAC,s='American Arenas'),
]
for dd in ['2027-01-02','2027-01-09','2027-01-16','2027-01-23']:
    te.append(dict(d=dd,t='9:00 AM',n='Heirloom Farmers Market in Oro Valley',v='Steam Pump Ranch',c='markets',desc='Year-round Saturday farmers market at Historic Steam Pump Ranch, winter hours 9 AM to 1 PM.',u=OV,s='Town of Oro Valley'))
run('tucson','Tucson, AZ',tv,te,399)
fv=[{'name':'108 E Route 66','url':'https://www.flagstaffarizona.org/events/','kind':'venue','town':'Flagstaff','lat':35.1977,'lng':-111.6482}]
fe=[dict(d='2026-12-28',t='See listing',n='12 Days of Yule: Pine Cone Bird Feeders',v='108 E Route 66',c='family',desc='Holiday nature activity making pine cone bird feeders in downtown Flagstaff.',u='https://www.flagstaffarizona.org/events/12-days-of-yule---nature-appreciation-pine-cone-bird-feeders/',s='Discover Flagstaff')]
run('flagstaff','Flagstaff, AZ',fv,fe,449)
