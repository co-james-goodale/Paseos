import json,re,datetime,collections,sys
today='2026-12-28'; to='2027-01-27'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def ev(v,d,n,**k):
    e=dict(id=slug(f"{v}-{d}-{n}"),d=d,n=n,v=v,**k); return e
CO_U='https://allevents.in/columbia/comedy'
new={'co':[
 (dict(name='Leisurehound Athletic Club',url=CO_U,kind='bar',town='Columbia',lat=34.0007,lng=-81.0348),None),
 (dict(name='Village at Sandhill',url=CO_U,kind='shopping center',town='Columbia',lat=34.0007,lng=-81.0348),None),
 (dict(name='Saluda Riverwalk',url='https://allevents.in/columbia/crafts',kind='park',town='West Columbia',lat=33.9935,lng=-81.0740),None),
 (dict(name='The Babylon Kino',url='https://allevents.in/columbia/crafts',kind='cinema',town='Columbia',lat=34.0007,lng=-81.0348),None),
 ],'gv':[]}
co_ev=[
 ev('Soda City Market','2027-01-30','Soda City Market',t='9:00 AM',c='markets',desc='Saturday street market on Main Street with farmers, makers and food vendors.',u='https://www.experiencecolumbiasc.com/soda-city-market/',s='Experience Columbia SC'),
 ev('Leisurehound Athletic Club','2027-01-22','Next Stop Comedy at Leisurehound Athletic Club',t='8:00 PM',c='comedy',u=CO_U,s='AllEvents'),
 ev('South Carolina State Fairgrounds','2027-01-21','Horror Circus',t='8:30 PM',c='family',desc='Touring horror themed circus show at the State Fairgrounds.',u=CO_U,s='AllEvents'),
 ev('Village at Sandhill','2027-02-13','Lovers and Friends Comedy Show',t='8:00 PM',c='comedy',u=CO_U,s='AllEvents'),
 ev('Colonial Life Arena','2027-03-26',"We Them Ones Comedy Tour: Mike Epps, Deon Cole, DC Young Fly & Kountry Wayne",t='8:00 PM',c='comedy',u=CO_U,s='AllEvents'),
 ev('Saluda Riverwalk','2027-01-09','27th Annual Millrace Massacre and Iceman Championship',t='9:30 AM',c='sports',sp='other',desc='Annual winter whitewater paddling race on the Saluda River.',u='https://allevents.in/columbia/crafts',s='AllEvents'),
 ev('The Babylon Kino','2027-02-21','Babylon Fest: Smartphone Film Festival',t='2:00 PM',c='film',u='https://allevents.in/columbia/crafts',s='AllEvents'),
]
gv_ev=[
 ev('Estate sale, Pelzer','2027-01-02',"Betty Boop's Privately Listed Sale",t='9:00 AM',c='estate',desc='One day private estate sale in Pelzer, 9 AM to 2 PM.',u='https://www.estatesales.net/SC/Greenville',s='estatesales.net'),
]
def run(key,old,area,adds,cap):
    d=json.load(open(old)); n0=len(d['events'])
    for v,_ in new[key]:
        if v['name'] not in {x['name'] for x in d['venues']}: d['venues'].append(v)
    V={x['name']:x for x in d['venues']}
    keep=[e for e in d['events'] if e['d']>=today or e.get('end','')>=today]
    keepd=[e for e in keep if e['d']<='2027-12-28']
    seen={(e['v'],e['d'],e['n'].lower()) for e in keepd}; ids={e['id'] for e in keepd}
    added=[]
    for e in adds:
        if (e['v'],e['d'],e['n'].lower()) in seen or e['id'] in ids: continue
        if any(x['v']==e['v'] and x['d']==e['d'] and (e['n'].split(':')[0].lower()[:12] in x['n'].lower()) for x in keepd): print('dupish',e['n']); continue
        vv=V[e['v']]; e.update(town=vv['town'],lat=vv['lat'],lng=vv['lng']); keepd.append(e); added.append(e)
    keepd.sort(key=lambda e:(e['d'],e['n']))
    assert len(keepd)<cap and all('town' in e and 'lat' in e for e in keepd)
    for e in keepd:
        for f in ('n','desc','v'):
            if f in e: assert '\u2014' not in e[f] and '--' not in e[f], e[f]
    out=dict(updatedAt=now,window={'from':today,'to':to},area=area,venues=d['venues'],events=keepd)
    json.dump(out,open(f'{key}_new.json','w'),ensure_ascii=False)
    print(key,n0,'->',len(keepd),'added',len(added),collections.Counter(e['c'] for e in keepd))
run('gv','gv_old.json','Greenville, SC',gv_ev,450)
run('co','co_old.json','Columbia, SC',co_ev,400)
