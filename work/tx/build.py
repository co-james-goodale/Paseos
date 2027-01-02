import json,re,sys,datetime
TODAY='2027-01-02'; TO='2027-02-01'; MAXD='2028-01-02'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def vinfo(d,name):
    for v in d['venues']:
        if v['name']==name: return v
def add(d,v,dt,n,c,t,u,s,end=None,p=None,desc=None,newv=None):
    if newv and not vinfo(d,v): d['venues'].append(newv)
    vi=vinfo(d,v); assert vi,v
    key=(v,dt,n.lower())
    if any((e['v'],e['d'],e['n'].lower())==key for e in d['events']): return 0
    e={'id':slug(f'{v} {dt} {n}')[:100].strip('-'),'d':dt,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s,'town':vi['town'],'lat':vi['lat'],'lng':vi['lng']}
    if end: e['end']=end
    if p: e['p']=p
    if desc: e['desc']=desc
    d['events'].append(e); return 1
def finish(d,name,cap):
    old=len(d['events'])
    d['events']=[e for e in d['events'] if max(e['d'],e.get('end',''))>=TODAY and e['d']<=MAXD]
    seen=set(); ev=[]
    for e in sorted(d['events'],key=lambda e:(e['d'],e['v'],e['n'])):
        k=(e['v'],e['d'],e['n'].lower())
        if k in seen: continue
        seen.add(k); ev.append(e)
    d['events']=ev[:cap]
    for e in ev: assert 'town' in e and 'lat' in e and 'lng' in e
    d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    d['window']={'from':TODAY,'to':TO}
    txt=json.dumps(d,ensure_ascii=False)
    assert '\u2014' not in txt and '--' not in txt, 'dash'
    json.dump(d,open(name,'w'),ensure_ascii=False)
    print(name,old,'->',len(d['events']))

ES='https://www.estatesales.net/TX/Dallas-Fort-Worth-Arlington'
dal=json.load(open('dal_old.json'))
n=0
DSO='https://www.dallassymphony.org/2026-27-season-at-a-glance/'
n+=add(dal,'Meyerson Symphony Center','2027-02-04','Strauss and Liszt with Jean-Yves Thibaudet','music','See listing',DSO,'Dallas Symphony Orchestra',end='2027-02-07')
n+=add(dal,'Meyerson Symphony Center',"2027-02-12","Bach's St. John Passion",'music','See listing',DSO,'Dallas Symphony Orchestra',end='2027-02-13')
n+=add(dal,'Meyerson Symphony Center','2027-02-26',"Disney and Pixar's UP in Concert",'music','See listing',DSO,'Dallas Symphony Orchestra',end='2027-02-28')
n+=add(dal,'Dallas Museum of Art','2027-01-15','Late Night at the Museum','crafts','7:00 PM','https://www.visitdallas.com/events/late-night-at-the-museum-4/','Visit Dallas',p='$0-$25',desc='An evening at the DMA with live music, cocktails, bites and interactive art, with access to the whole museum.')
n+=add(dal,'Estate sale, ZIP 75075','2026-12-31',"New Year's Eve, New Year's Day and Weekend Estate Blowout",'estate','9:00 AM',ES,'estatesales.net',end='2027-01-03')
n+=add(dal,'Estate sale, ZIP 75126','2026-12-31','New Years Gallery Sale','estate','See listing',ES,'estatesales.net',end='2027-01-03',newv={'name':'Estate sale, ZIP 75126','url':ES,'kind':'estate sale','town':'Garland','lat':32.9126,'lng':-96.6389})
print('dal added',n)
finish(dal,'dal_new.json',449)

fw=json.load(open('fw_old.json'))
n=0
n+=add(fw,'Estate sale, ZIP 76108','2027-01-02','White Settlement Estate Sale','estate','9:00 AM',ES,'estatesales.net',end='2027-01-03')
print('fw added',n)
finish(fw,'fw_new.json',399)
