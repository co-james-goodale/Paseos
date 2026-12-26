import json,re,copy,datetime,sys
TODAY='2026-12-26';TO='2027-01-25'
def slug(s): 
    s=s.lower().replace('&','and').replace('é','e').replace('á','a').replace('ó','o')
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s)).strip('-')
def mk(doc,v,d,n,c,t,u,s,sp=None,p=None,desc=None,end=None):
    ven=[x for x in doc['venues'] if x['name']==v][0]
    e={'id':slug(f"{v}-{d}-{n}"),'d':d,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s,'town':ven['town'],'lat':ven['lat'],'lng':ven['lng']}
    if sp:e['sp']=sp
    if p:e['p']=p
    if desc:e['desc']=desc
    if end:e['end']=end
    return e
m=json.load(open('miami_old.json'));f=json.load(open('ftl_old.json'))
TMK='https://www.ticketmaster.com/kaseya-center-boletos-miami/venue/106601?page=2'
TMK3='https://www.ticketmaster.com/kaseya-center-boletos-miami/venue/106601?page=3'
FIL='https://www.ticketmaster.com/the-fillmore-miami-beach-at-jackie-billets-miami-beach/venue/107452'
LN='https://www.livenation.com/venue/KovZpZA6AEaA/hard-rock-live-events'
K='Kaseya Center';FM='Fillmore Miami Beach'
newm=[
 mk(m,'Baron Estate Sales','2026-12-26','Gallery Open on Saturday','estate','9:00 AM','https://www.estatesales.net/FL/Miami/33176/5198487','estatesales.net'),
 mk(m,K,'2027-02-14','Brooklyn Nets vs Miami HEAT','sports','1:00 PM',TMK,'Ticketmaster',sp='basketball'),
 mk(m,K,'2027-02-15','San Antonio Spurs vs Miami HEAT','sports','5:00 PM',TMK,'Ticketmaster',sp='basketball'),
 mk(m,K,'2027-02-27','BKFC presents KnuckleMania VII','sports','8:00 PM',TMK,'Ticketmaster',sp='other'),
 mk(m,K,'2027-03-02','Toronto Raptors vs Miami HEAT','sports','7:30 PM',TMK3,'Ticketmaster',sp='basketball'),
 mk(m,K,'2027-03-03','Toronto Raptors vs Miami HEAT','sports','7:30 PM',TMK3,'Ticketmaster',sp='basketball'),
 mk(m,K,'2027-03-06','Indiana Pacers vs Miami HEAT','sports','3:00 PM',TMK3,'Ticketmaster',sp='basketball'),
 mk(m,K,'2027-03-08','Phoenix Suns vs Miami HEAT','sports','7:30 PM',TMK3,'Ticketmaster',sp='basketball'),
 mk(m,K,'2027-03-10','Orlando Magic vs Miami HEAT','sports','7:00 PM',TMK3,'Ticketmaster',sp='basketball'),
 mk(m,K,'2027-03-11','Jay Wheeler: LVF Tour','music','8:00 PM',TMK3,'Ticketmaster'),
 mk(m,K,'2027-03-12','Don Omar: The Last King World Tour','music','8:00 PM',TMK3,'Ticketmaster'),
 mk(m,K,'2027-03-13','Hans Zimmer Live: The Next Level','music','8:00 PM',TMK3,'Ticketmaster'),
 mk(m,FM,'2027-02-20','Made In Colombia En Vivo','music','8:00 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-03-03','Warrior Family Foundation Benefit Concert ft Kip Moore','music','7:00 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-03-04','Antonio Orozco','music','8:00 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-03-07','Swan Lake by International Ballet Stars','film','2:00 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-03-11','Pedro Capó: Fulanito Tour 2027','music','8:00 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-03-14','brakence: the marroW tour','music','8:00 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-03-15','Dr. Neil deGrasse Tyson: Search for Life in the Universe','family','7:30 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-03-18','Death Cab for Cutie: I Built You a Tower Tour','music','8:00 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-03-20','New Order','music','8:00 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-03-21','New Order','music','8:00 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-04-01','Brit Floyd: Animals 50 World Tour 2027','music','7:30 PM',FIL,'Ticketmaster'),
 mk(m,FM,'2027-04-02','Milo J','music','8:00 PM',FIL,'Ticketmaster'),
]
H='Hard Rock Live';VL='https://www.visitlauderdale.com/articles/post/top-farmers-markets-in-greater-fort-lauderdale/'
LO='https://www.visitlauderdale.com/event/las-olas-oceanside-park-farmers-antique-and-artisan-market/33238/amp/'
newf=[
 mk(f,H,'2027-05-09','Isabel Pantoja: Marinero de Luces Tour','music','8:00 PM',LN,'Live Nation'),
 mk(f,H,'2027-08-14','Jo Koy Live','comedy','8:00 PM',LN,'Live Nation'),
]
# weekly market extensions, copied from existing template events
def ext(doc,tmpl_id_part,dates):
    t=[e for e in doc['events'] if tmpl_id_part in e['id']][-1]
    out=[]
    for d in dates:
        e=copy.deepcopy(t);e['d']=d;e['id']=re.sub(r'\d{4}-\d{2}-\d{2}',d,t['id'],count=1);out.append(e)
    return out
newf+=ext(f,'las-olas-oceanside-park-2027-01-09',['2027-01-16','2027-01-23'])
newf+=ext(f,'yellow-green-farmers-market-2027-01-09',['2027-01-16','2027-01-23'])
newf+=ext(f,'new-river-open-air-market-2027-01-10',['2027-01-17','2027-01-24'])
newf+=ext(f,'pompano-beach-cultural-center-2027-01-09',['2027-01-23'])
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
for doc,new,out,cap in ((m,newm,'miami_new.json',450),(f,newf,'ftl_new.json',450)):
    old=len(doc['events'])
    ev=[e for e in doc['events'] if max(e['d'],e.get('end',e['d']))>=TODAY and e['d']<='2027-12-26']
    key=lambda e:(e['v'].lower(),e['d'],slug(e['n']))
    seen={key(e) for e in ev}; ids={e['id'] for e in ev}
    vd={(e['v'],e['d']) for e in ev}
    added=0
    for e in new:
        if key(e) in seen or e['id'] in ids: print('dup',e['id']);continue
        if (e['v'],e['d']) in vd and e['c']!='markets' and e['v']!='Hard Rock Live': print('venue-date clash',e['id'])
        ev.append(e);seen.add(key(e));ids.add(e['id']);added+=1
    ev.sort(key=lambda e:(e['d'],e['t'],e['n']))
    assert len(ev)<cap and len(ev)>=old/2
    for e in ev:
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None
        assert '\u2014' not in json.dumps(e,ensure_ascii=False) and '--' not in e['n']+e.get('desc','')
    doc2={'updatedAt':now,'window':{'from':TODAY,'to':TO},'area':doc['area'],'venues':doc['venues'],'events':ev}
    json.dump(doc2,open(out,'w'),ensure_ascii=False,separators=(',',':'))
    import collections
    print(out,'old',old,'new',len(ev),'added',added,dict(collections.Counter(e['c'] for e in ev)))
