import json,re,datetime
TODAY='2026-12-26'; TO='2027-01-25'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(*p): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-','-'.join(p).lower())).strip('-')
def mk(v,d,t,n,c,u,s,venues,**kw):
    ven=next(x for x in venues if x['name']==v)
    e=dict(id=slug(v,d,n),d=d,t=t,n=n,v=v,c=c,u=u,s=s,town=ven['town'],lat=ven['lat'],lng=ven['lng'])
    e.update(kw); return e
def finish(fn,out,new,newvenues,drop_ids=()):
    d=json.load(open(fn)); before=len(d['events'])
    d['venues']+= [v for v in newvenues if v['name'] not in {x['name'] for x in d['venues']}]
    evs=[e for e in d['events'] if (e['d']>=TODAY or e.get('end','')>=TODAY) and e['id'] not in drop_ids]
    for e in new(d['venues']):
        key=(e['v'],e['d'],e['n'].lower())
        if any((x['v'],x['d'],x['n'].lower())==key or x['id']==e['id'] for x in evs): continue
        evs.append(e)
    for e in evs: assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None
    evs.sort(key=lambda e:(e['d'],e['id']))
    assert len(evs)<450
    d['events']=evs; d['updatedAt']=now; d['window']={'from':TODAY,'to':TO}
    json.dump(d,open(out,'w'),ensure_ascii=False)
    import collections
    print(out,before,'->',len(evs),dict(collections.Counter(e['c'] for e in evs)))
AE='AllEvents'
def sav_new(V):
    return [
     mk('Kind of Blue','2026-12-26','8:00 PM','Stee and Ear Candy Special Show','music','https://allevents.in/hilton-head/stee-and-ear-candy-special-show/200031370412742',AE,V),
     mk('Kind of Blue','2026-12-29','7:00 PM','Global Grand Dueling Pianos','music','https://allevents.in/hilton-head/global-grand-dueling-pianos/200031370413648',AE,V),
     mk('Kind of Blue','2026-12-31','5:00 PM','The Golden Hour: A Motown Review','music','https://allevents.in/hilton-head/the-golden-hour-a-motown-review/200031370419929',AE,V),
     mk('Kind of Blue','2026-12-31','8:30 PM','The Midnight Gala with Stee and Ear Candy','music','https://allevents.in/hilton-head/the-midnight-gala-with-stee-and-ear-candy/200031370414454',AE,V),
     mk('Kind of Blue','2027-01-02','8:00 PM','Beth Inabinett and For The Funk Of It','music','https://allevents.in/hilton-head/the-return-of-beth-inabinett-and-for-the-funk-of-it/200031370412641',AE,V),
     mk('Watusi Cafe','2027-01-03','10:00 AM','The Wild Lowcountry Book Release Party','family','https://allevents.in/hilton-head/the-wild-lowcountry-book-release-party/200031365975613',AE,V),
    ]
savv=[{'name':'Watusi Cafe','url':'https://allevents.in/hilton-head','kind':'cafe','town':'Hilton Head Island','lat':32.2163,'lng':-80.7526}]
def aug_new(V):
    return [mk('Estate Sale (Augusta area)','2027-01-15','See listing','Mid-Century Modern and Eclectic Estate Sale','estate','https://www.estatesales.net/GA/Augusta/30909/5195586','estatesales.net',V,desc='Estate sale of mid-century modern and eclectic furnishings, with early access by appointment.')]
finish('sav.json','sav_out.json',sav_new,savv)
finish('aug.json','aug_out.json',aug_new,[],drop_ids={'estate-sale-evans-area-2026-12-20-jones-creek-odyssey-estate-sale'})
