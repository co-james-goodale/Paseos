import json, re, datetime
TODAY='2026-12-29'; TO='2027-01-28'; MAXD='2027-12-29'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return set(w for w in re.findall(r'[a-z0-9]+',s.lower()) if len(w)>2 and w not in ('the','and','tour','with','live','presents'))
AAF='https://americanarenas.com/city/tucson-events/family/'
AAJ='https://americanarenas.com/city/tucson-events/shows/january/'
ALF='https://allevents.in/flagstaff-az'
T=[]
def tv(d,t,n,v,c,u,s,p=None,sp=None,end=None,desc=None):
    T.append(dict(d=d,t=t,n=n,v=v,c=c,u=u,s=s,p=p,sp=sp,end=end,desc=desc))
for d,t,p in [('2026-12-30','6:30 PM','From $11'),('2026-12-31','1:00 PM','From $11'),('2027-01-01','4:00 PM','From $11'),('2027-01-02','1:00 PM','From $12'),('2027-01-03','2:30 PM','From $63'),('2027-01-04','6:30 PM','From $11')]:
    tv(d,t,'Marinelli Bros Circus','Park Place Mall','family',AAF,'American Arenas',p,desc='Traveling family circus under the big top at Park Place Mall, with several shows on some days.')
for d,t in [('2027-01-08','6:00 PM'),('2027-01-09','1:00 PM'),('2027-01-10','1:00 PM'),('2027-01-11','6:00 PM'),('2027-01-14','6:00 PM'),('2027-01-15','6:00 PM')]:
    tv(d,t,'Zoppe Family Circus','Mercado District','family',AAF,'American Arenas','From $63',desc='Old world Italian family circus in a one ring tent at the Mercado District.')
tv('2027-01-07','7:30 PM','Josh Gates','Rialto Theatre','family',AAF,'American Arenas','From $67')
tv('2027-01-08','7:30 PM','Steely Dead','La Rosa','music',AAJ,'American Arenas','From $49')
tv('2027-01-10','8:45 PM','Candlelight: The Best of Joe Hisaishi','La Rosa','music',AAJ,'American Arenas','From $68')
tv('2027-01-15','7:30 PM','Paranormal Cirque Nightmare','Tucson Mall','family',AAJ,'American Arenas','From $49')
tv('2027-01-15','8:00 PM','Zeppelin USA','Rialto Theatre','music',AAJ,'American Arenas')
tv('2027-01-16','8:00 PM','2000s Rave','La Rosa','music',AAJ,'American Arenas')
tv('2027-01-23','7:00 PM','Mosh For Mental Health','191 Toole','music',AAJ,'American Arenas')
tv('2027-01-23','7:00 PM','Rock & Roll at The Rialto','Rialto Theatre','music',AAJ,'American Arenas')
tv('2027-01-24','7:00 PM','Extreme Dwarfanators Wrestling','5320 E Bellevue St','sports',AAJ,'American Arenas',sp='other')
tv('2027-01-24','7:00 PM','The Man In Black: Tribute To Johnny Cash','Fox Tucson Theatre','music',AAJ,'American Arenas')
tv('2027-01-31','7:00 PM','The Play That Goes Wrong','Temple of Music and Art','film',AAF,'American Arenas')
tv('2027-02-02','7:30 PM','The Outsiders','Centennial Hall','film',AAF,'American Arenas')
tv('2027-02-06','7:30 PM','The Pirates of Penzance','Linda Ronstadt Music Hall','film',AAF,'American Arenas')
tv('2027-02-18','7:30 PM','Ballet Folklorico','Centennial Hall','film',AAF,'American Arenas')
tv('2027-02-23','7:30 PM','The Bodyguard: The Musical','Centennial Hall','film',AAF,'American Arenas')
tv('2027-02-26','7:00 PM','Swan Lake','Fox Tucson Theatre','film',AAF,'American Arenas')
tv('2027-03-03','7:30 PM','Black Grace','Centennial Hall','film',AAF,'American Arenas')
tv('2027-03-10','7:30 PM','The Lion King','Centennial Hall','film',AAF,'American Arenas')
tv('2027-03-13','7:30 PM','La Traviata','Linda Ronstadt Music Hall','film',AAF,'American Arenas')
tv('2027-03-14','7:00 PM','Gem of the Ocean','Temple of Music and Art','film',AAF,'American Arenas')
tv('2027-01-28','10:00 AM','Tucson Auto Museum Liquidation Auction','Estate sale (85750)','estate','https://www.estatesales.net/AZ/Tucson/85750/5193951','EstateSales.net',desc='Kruse Auctions sale of the Tucson Auto Museum collection, including vintage vehicles and signs.')

F=[]
def fv(d,t,n,v,c,u,s,p=None,sp=None,end=None,desc=None):
    F.append(dict(d=d,t=t,n=n,v=v,c=c,u=u,s=s,p=p,sp=sp,end=end,desc=desc))
fv('2026-12-31','8:30 PM',"Jimmy D's Five Spot New Year's Eve Celebration","Jimmy D's Five Spot",'music','https://allevents.in/flagstaff/jimmy-ds-five-spot-new-years-eve-celebration/100002006344765202','AllEvents','USD 34 to 130')
for d,u in [('2027-01-02','https://www.snowbowl.ski/event/collision-camp-28/2027-01-02/'),('2027-01-09','https://www.snowbowl.ski/event/collision-camp-29/2027-01-09/')]:
    fv(d,'10:30 AM','Collision Camp','Arizona Snowbowl','family',u,'Arizona Snowbowl','Free')
fv('2027-01-06','6:00 PM','Trivia Night at Basecamp','Arizona Snowbowl','family','https://www.snowbowl.ski/event/trivia-night-at-basecamp-2/2027-01-06/','Arizona Snowbowl')
fv('2027-01-13','6:30 PM',"RBB Hosting the Charly's Blues Jam","Charly's Pub & Grill",'music','https://allevents.in/flagstaff/rbb-hosting-the-charlys-blues-jam/200031331302643','AllEvents')
fv('2027-01-16','1:30 PM','Flagstaff Mall Presents a K-Pop Party','Flagstaff Mall','family','https://allevents.in/flagstaff/flagstaff-mall-presents-a-k-pop-party/200031278542316','AllEvents')
fv('2027-01-16','7:00 PM','January Flagstaff Foundry','Momentum Aerial','film','https://allevents.in/flagstaff/january-flagstaff-foundry/200031398181435','AllEvents')
fv('2027-02-06','7:00 PM','Love Letters: A Valentines Fundraiser Gala','Theatrikos Theatre','film','https://allevents.in/flagstaff/love-letters-a-valentines-fundraiser-gala/200031348667228','AllEvents')
fv('2027-02-11','See listing','I Heart Pluto Festival','Lowell Observatory','family','https://www.flagstaffarizona.org/winter/','Discover Flagstaff',end='2027-02-15')
fv('2027-02-27','4:00 PM','Master Chorale of Flagstaff: Counting Time','Sinagua Middle School','music','https://allevents.in/flagstaff/master-chorale-of-flagstaff-presents-counting-time/200031346628710','AllEvents')
fv('2027-02-27','9:30 PM','The Originals vs Skariginals','The Gopher Hole Pub','music','https://allevents.in/flagstaff/the-originals-vs-skariginals-flagstaff-az/200031368966949','AllEvents')
fv('2027-03-06','8:00 PM','Jason Carter Band','Hotel Monte Vista','music','https://allevents.in/flagstaff/jason-carter-band/200031024864225','AllEvents')
fv('2027-03-27','8:30 AM','Lucky 5K/10K/Half Marathon','Buffalo Park','sports','https://allevents.in/flagstaff/lucky-5k-10k-half-marathon-flagstaff/200031077749814','AllEvents',sp='other')
fv('2027-03-05','4:00 PM','Celebrate Sedona!','Sedona Arts Center','crafts','https://sedonaartscenter.org/event/celebrate-sedona-march-5-2027-4-6pm/','Sedona Arts Center')
fv('2027-03-05','12:00 PM','46th Annual Friends Juried Art Exhibition and Sale','Sedona Arts Center','crafts','https://sedonaartscenter.org/event/46th-annual-friends-juried-art-exhibition-and-sale-2027/','Sedona Arts Center',end='2027-04-18')

NEWV={
 "Jimmy D's Five Spot":dict(url=ALF,kind='bar',town='Flagstaff',lat=35.1983,lng=-111.6513),
 'Sinagua Middle School':dict(url=ALF,kind='school',town='Flagstaff',lat=35.1983,lng=-111.6513),
 'The Gopher Hole Pub':dict(url=ALF,kind='bar',town='Flagstaff',lat=35.1983,lng=-111.6513),
 'Buffalo Park':dict(url=ALF,kind='park',town='Flagstaff',lat=35.1983,lng=-111.6513),
}
def merge(fn,cands,area,maxn,recat={}):
    d=json.load(open(fn)); before=len(d['events'])
    vmap={v['name']:v for v in d['venues']}
    ev=[]
    for e in d['events']:
        last=e.get('end') or e['d']
        if last<TODAY or e['d']>MAXD: continue
        if e['id'] in recat: e['c']=recat[e['id']]
        ev.append(e)
    dropped=before-len(ev)
    added=[];newv=[]
    for c in cands:
        last=c['end'] or c['d']
        if last<TODAY: continue
        dup=False
        for e in ev:
            if e['d']==c['d'] and (e['v']==c['v'] or norm(e['n'])==norm(c['n'])) and (norm(e['n'])&norm(c['n'])): dup=True;break
            if e['d']==c['d'] and slug(e['n'])==slug(c['n']): dup=True;break
        if dup: continue
        if c['v'] not in vmap:
            nv=dict(name=c['v'],**NEWV[c['v']]); d['venues'].append(nv); vmap[c['v']]=nv; newv.append(c['v'])
        V=vmap[c['v']]
        e=dict(id=slug(f"{c['v']}-{c['d']}-{c['n']}"),d=c['d'],t=c['t'],n=c['n'],v=c['v'],c=c['c'],u=c['u'],s=c['s'],town=V['town'],lat=V['lat'],lng=V['lng'])
        for k in ('end','p','sp','desc'):
            if c[k]: e[k]=c[k]
        ev.append(e); added.append(e)
    # dedupe ids
    seen=set(); out=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['n'])):
        if e['id'] in seen: continue
        seen.add(e['id']); out.append(e)
    out=out[:maxn]
    for e in out: assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None, e
    for s in ['desc','n','p']:
        for e in out:
            if s in e: assert '\u2014' not in e[s] and '--' not in e[s], e
    d['events']=out
    d['updatedAt']=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    d['window']={'from':TODAY,'to':TO}; d['area']=area
    json.dump(d,open(fn.replace('.json','_new.json'),'w'),ensure_ascii=False)
    from collections import Counter
    print(fn,'before',before,'dropped past',dropped,'added',len(added),'final',len(out),'newvenues',newv)
    print(Counter(e['c'] for e in out))
    for e in added: print('  +',e['d'],e['n'],'|',e['v'])
merge('tuc.json',T,'Tucson, AZ',399,{'fox-tucson-theatre-2027-01-29-zoltan-kaszas-road-warrior-tour':'comedy','fox-tucson-theatre-2027-02-20-mojo-brookzz':'comedy'})
merge('flg.json',F,'Flagstaff, AZ',449)
