import json,re,sys,datetime,collections
S='/tmp/claude-0/-home-claude-paseos/74b8e56d-4952-5e80-843d-801de06e7e4e/scratchpad'
OUT='/home/claude/paseos/build'
TODAY='2026-12-24'; TO='2027-01-23'; MAXD='2027-12-24'
TOWNS={'Downtown':(38.5816,-121.4944),'Old Sacramento':(38.5843,-121.5049),'Midtown':(38.5738,-121.4790),'East Sacramento':(38.5700,-121.4550),'West Sacramento':(38.5805,-121.5302),'Roseville':(38.7521,-121.2880),'Folsom':(38.6780,-121.1761),'Elk Grove':(38.4088,-121.3716),'Davis':(38.5449,-121.7405),
'Fresno':(36.7378,-119.7871),'Tower District':(36.7570,-119.7990),'Clovis':(36.8252,-119.7029),'Madera':(36.9613,-120.0607),'Visalia':(36.3302,-119.2921),
'Palm Springs':(33.8303,-116.5453),'Cathedral City':(33.7797,-116.4653),'Rancho Mirage':(33.7397,-116.4128),'Palm Desert':(33.7222,-116.3745),'Indian Wells':(33.7178,-116.3400),'La Quinta':(33.6634,-116.3100),'Indio':(33.7206,-116.2156)}
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
import unicodedata
def norm(s): return re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
EW='https://www.eventworld.com/sacramento-ca/concerts/january'
NEW={'sac':[],'fre':[],'ps':[]}
def A(k,d,t,n,v,c,u,s,p=None,end=None,sp=None,desc=None,newv=None):
    e=dict(d=d,t=t,n=n,v=v,c=c,u=u,s=s)
    if p: e['p']=p
    if end: e['end']=end
    if sp: e['sp']=sp
    if desc: e['desc']=desc
    NEW[k].append((e,newv))
# Sacramento
for d,n,v,p in [('2027-01-01','Lord Huron','Channel 24','Tickets from $137'),('2027-01-08','Styx','The Venue at Thunder Valley Casino Resort','Tickets from $91'),
 ('2027-01-10','Armed For Apocalypse & Conjurer','Cafe Colonial',None),('2027-01-10','Swirlies',"Starlet Room at Harlow's",'Tickets from $68'),
 ('2027-01-11','Mustard Plug','Goldfield Trading Post Roseville','Tickets from $45'),('2027-01-12','Black Flag','Goldfield Trading Post Roseville','Tickets from $46'),
 ('2027-01-14','AJ McLean','Ace of Spades','Tickets from $48'),('2027-01-15','Pedro Fernández','Hard Rock Live Sacramento','Tickets from $74'),
 ('2027-01-16','New Edition','The Venue at Thunder Valley Casino Resort','Tickets from $171'),('2027-01-16','Yächtley Crëw','Hard Rock Live Sacramento','Tickets from $43'),
 ('2027-01-16','Artifakts & parkbreezy','The Rink Studios','Tickets from $47'),('2027-01-20','Jesse Cook','Crest Theatre','Tickets from $50'),
 ('2027-01-20','ALLEYCVT','Channel 24','Tickets from $46'),('2027-01-22','Scary Kids Scaring Kids','Goldfield Trading Post Roseville','Tickets from $46'),
 ('2027-01-22','Flo Rida & Mitchell Tenpenny','The Venue at Thunder Valley Casino Resort','Tickets from $84'),('2027-01-22','Teenage Bottlerocket','Old Ironsides','Tickets from $43'),
 ('2027-01-23','Alien Ant Farm','Goldfield Trading Post Roseville','Tickets from $51'),('2027-01-23','John Waite','The Venue at Thunder Valley Casino Resort','Tickets from $116'),
 ('2027-01-23','The Drowns',"Starlet Room at Harlow's",'Tickets from $38')]:
    A('sac',d,'See listing',n,v,'music',EW,'Eventworld',p)
G1='https://www.golden1center.com/events/detail/pbr-2027/'
for d,t in [('2027-01-29','6:45 PM'),('2027-01-30','6:45 PM'),('2027-01-31','1:45 PM')]:
    A('sac',d,t,'PBR','Golden 1 Center','sports',G1,'Golden 1 Center',sp='other',desc='Professional Bull Riders bring top-tier bull riding to downtown Sacramento.')
A('sac','2026-12-23','See listing','15th Annual Small Treasures Show and Sale','Elk Grove Fine Arts Center','crafts','https://www.visitsacramento.com/events/this-weekend/','Visit Sacramento',end='2026-12-26',
  newv={'name':'Elk Grove Fine Arts Center','url':'https://www.visitsacramento.com/events/this-weekend/','kind':'gallery','town':'Elk Grove'})
A('sac','2026-12-28','11am to 3pm',"Year End Clearance Sale at Schiff's Estate Sale Building & Garden",'Estate sale, Sacramento 95815','estate','https://www.estatesales.net/CA/Sacramento/95815/5196174','EstateSales.net',end='2026-12-31')
A('sac','2026-12-26','9am to 2pm','Dapper in Davis Estate Sale','Estate sale, Davis 95616','estate','https://www.estatesales.net/CA/Davis/95616/5197506','EstateSales.net',end='2026-12-28')
A('sac','2027-01-08','9am to 2pm','Roseville Estate Sale Extravaganza','Estate sale, Roseville 95747','estate','https://www.estatesales.net/CA/Roseville/95747/5195271','EstateSales.net',end='2027-01-10')
# Fresno
CF='https://concertfix.com/concerts/fresno-ca'; EWF='https://www.eventworld.com/fresno-ca/concerts/january'; SKF='https://app.songkick.com/metro-areas/23682-us-fresno/2027'
C50='https://concerts50.com/show/candlelight-tribute-to-adele-in-fresno-tickets-jan-15-2027'; RYS='https://www.rateyourseats.com/tickets/fresno-state-bulldogs-basketball'
SK26='https://songkick.com/metro-areas/23682-us-fresno/2026'; TG='https://theater.guide/venue/saroyan-theatre-at-fresno-convention-center/'
F=[('2026-12-26','See listing','Said the Sky','Valdez Hall','music',SK26,'Songkick',None),
('2026-12-26','See listing','Headshine','BarrelHouse Brewing Co. Fresno','music',SK26,'Songkick',None),
('2026-12-27','8:00 PM','6th Annual One Direction Night','Strummer\'s','music',CF,'ConcertFix','starting from $29.00'),
('2026-12-30','9:00 PM','2016 Night NYE Eve Party',"Strummer's",'music',CF,'ConcertFix','starting from $27.00'),
('2027-01-02','8:00 PM','K-Pop Night',"Strummer's",'music',CF,'ConcertFix','starting from $27.00'),
('2027-01-08','6:15 PM','Candlelight: Coldplay & Imagine Dragons','The Grand 1401','music',CF,'ConcertFix','starting from $96.00'),
('2027-01-08','8:30 PM','Candlelight: Tribute to Juan Gabriel on Strings','The Grand 1401','music',CF,'ConcertFix','starting from $98.00'),
('2027-01-08','See listing','L.A. Guns','Tower Theatre','music',EWF,'Eventworld','Tickets from $54'),
('2027-01-09','See listing','DJ Pauly D','Rainbow Ballroom','music',EWF,'Eventworld','Tickets from $79'),
('2027-01-09','See listing','Casual','Summer Fox Brewery Tower','music',SKF,'Songkick',None),
('2027-01-09','See listing','Los Acosta and Los Cadetes de Rigoberto Cantu','Los Arcos Night Club','music',SKF,'Songkick',None),
('2027-01-09','7:00 PM','Ari Matti','Tower Theatre','comedy',CF,'ConcertFix','starting from $82.00'),
('2027-01-09','10:00 PM','Ari Matti (10 PM show)','Tower Theatre','comedy',CF,'ConcertFix','starting from $82.00'),
('2027-01-09','8:00 PM','Dead Boys',"Strummer's",'music',CF,'ConcertFix',None),
('2027-01-09','9:00 PM','House Party: 2010s Night',"Strummer's",'music',CF,'ConcertFix','starting from $43.00'),
('2027-01-11','See listing','Dopethrone','Summer Fox Brewing Company Van Ness','music',SKF,'Songkick',None),
('2027-01-13','See listing','Black Flag','Tioga Sequoia Brewery','music',EWF,'Eventworld','Tickets from $78'),
('2027-01-14','8:00 PM','Tommy Castro and The Painkillers','Tower Theatre','music',CF,'ConcertFix','starting from $58.00'),
('2027-01-15','6:15 PM','Candlelight: Tribute to Adele','The Grand 1401','music',C50,'Concerts50','Tickets from $35'),
('2027-01-15','8:30 PM','Candlelight: The Best of Joe Hisaishi','The Grand 1401','music',C50,'Concerts50',None),
('2027-01-15','9:00 PM','The Nu Metal Party',"Strummer's",'music',CF,'ConcertFix','starting from $34.00'),
('2027-01-15','See listing','The Untouchables','Fulton 55','music',EWF,'Eventworld','Tickets from $54'),
('2027-01-15','See listing','Grupo Aficion','Los Arcos Night Club','music',SKF,'Songkick',None),
('2027-01-16','9:00 PM','MySpace Nite',"Strummer's",'music',CF,'ConcertFix','starting from $34.00'),
('2027-01-21','See listing','Phil Johnson','The Lincoln Pub & Grub','music',SKF,'Songkick',None),
('2027-01-22','See listing','Régulo Caro','Rainbow Ballroom','music',EWF,'Eventworld','Tickets from $77'),
('2027-01-22','See listing','Stunna Girl','Los Arcos Night Club','music',EWF,'Eventworld','Tickets from $55'),
('2027-01-23','7:00 PM','Scary Kids Scaring Kids',"Strummer's",'music',CF,'ConcertFix','starting from $53.00'),
('2027-01-23','See listing','Los Desvelados and Los Pistones de Uriel Valdez','Los Arcos Night Club','music',SKF,'Songkick',None),
('2027-01-25','See listing','Yamandu Costa','Paul Shaghoian Concert Hall','music',EWF,'Eventworld',None),
('2027-01-26','8:00 PM','Merkules',"Strummer's",'music',CF,'ConcertFix','starting from $49.00'),
('2027-01-28','See listing','Saidan and TRHÄ','Summer Fox Brewery Tower','music',SKF,'Songkick',None),
('2027-01-28','See listing','Sev Lezu','Procreations Brewing Company','music',SKF,'Songkick',None),
('2027-01-29','See listing','Forever Grey','Fulton 55','music',EWF,'Eventworld','Tickets from $40'),
('2027-01-30','See listing','Metalachi','Fulton 55','music',EWF,'Eventworld','Tickets from $66'),
('2027-01-30','2:00 PM','Be Like Blippi','Saroyan Theatre','family',TG,'Theater Guide','From $60'),
('2027-02-02','7:30 PM','Jersey Boys','Saroyan Theatre','film',TG,'Theater Guide','From $70'),
('2027-02-03','7:30 PM','Jersey Boys','Saroyan Theatre','film',TG,'Theater Guide','From $70'),
('2027-02-04','7:30 PM','Jersey Boys','Saroyan Theatre','film',TG,'Theater Guide','From $68'),
('2027-02-05','7:30 PM','Tig Notaro','Warnors Theatre','comedy',TG,'Theater Guide',None),
('2027-02-11','8:00 PM','Tom Segura','Saroyan Theatre','comedy',TG,'Theater Guide','From $71'),
('2027-02-12','See listing','Dwight Yoakam','Warnors Theatre','music',SK26,'Songkick',None),
('2027-02-27','6:00 PM','Big Jay Oakerson','Tower Theatre','comedy',TG,'Theater Guide',None)]
for d,t,n,v,c,u,s,p in F: A('fre',d,t,n,v,c,u,s,p)
A('fre','2027-01-23','See listing','Jurassic Rock 2027','Fulton 55','music',SKF,'Songkick',end='2027-01-24')
for d,t,o in [('2027-01-03','1:00 PM','Washington State'),('2027-01-13','8:00 PM','Gonzaga'),('2027-01-20','6:00 PM','Boise State'),('2027-01-23','1:30 PM','Texas State')]:
    A('fre',d,t,'Fresno State vs '+o,'Save Mart Center','sports',RYS,'RateYourSeats',sp='basketball')
A('fre','2027-01-28','7:00 PM','Disney On Ice: Jump In!','Save Mart Center','family','https://gvwire.com/2026/10/13/disney-on-ice-bringing-more-than-50-characters-to-fresnos-save-mart-center-in-january/','GV Wire',end='2027-01-31',
  desc='Disney On Ice skates into Fresno with more than 50 Disney characters across seven shows.')
# Palm Springs
AA='https://americanarenas.com/city/palm-springs-ca-events/january/'; AAV='https://americanarenas.com/venue/acrisure-arena/'
SK7='https://songkick.com/metro-areas/35680-us-palm-springs/january-2027'; SK6='https://songkick.com/metro-areas/35680-us-palm-springs/2026'
P=[('2026-12-26','See listing','Mariachi Divas','Plaza Theatre','music',SK6,'Songkick',None),
('2026-12-27','See listing','The Phil Collins Experience','The Show at Agua Caliente','music',SK6,'Songkick',None),
('2026-12-31','See listing','KC and the Sunshine Band and Village People','The Show at Agua Caliente','music',SK6,'Songkick',None),
('2026-12-31','See listing','Liquid Blue','Agua Caliente Casino Palm Springs','music',SK6,'Songkick',None),
('2027-01-01','See listing','Totally Tubular Festival 2027','The Show at Agua Caliente','music',SK7,'Songkick',None),
('2027-01-03','3:00 PM','The Magical Music of Motown','Plaza Theatre','music',AA,'American Arenas','From $125'),
('2027-01-05','7:30 PM','Bianca Del Rio','Plaza Theatre','comedy',AA,'American Arenas','From $93'),
('2027-01-06','7:30 PM','Bianca Del Rio','Plaza Theatre','comedy',AA,'American Arenas','From $93'),
('2027-01-07','See listing','Palm Springs International Film Awards','Palm Springs Convention Center','film',SK7,'Songkick',None),
('2027-01-08','See listing','Marc Martel and One Vision of Queen','The Show at Agua Caliente','music',SK7,'Songkick',None),
('2027-01-09','See listing','Common Kings','The Show at Agua Caliente','music',SK7,'Songkick',None),
('2027-01-15','See listing','Victor Trevino Jr.','The Show at Agua Caliente','music',SK7,'Songkick',None),
('2027-01-16','See listing','Öof Tatata','The Show at Agua Caliente','music',SK7,'Songkick',None),
('2027-01-20','7:00 PM','Hurricane Diane','Dezart Performs Playhouse','film',AA,'American Arenas','From $112'),
('2027-01-20','7:30 PM','The Man In Black: Tribute To Johnny Cash','Plaza Theatre','music',AA,'American Arenas','From $56'),
('2027-01-21','7:00 PM','Samantha Bee','Plaza Theatre','comedy',AA,'American Arenas','From $80'),
('2027-01-22','7:00 PM','Hurricane Diane','Dezart Performs Playhouse','film',AA,'American Arenas','From $132'),
('2027-01-22','7:30 PM','Evita','Palm Canyon Theatre','film',AA,'American Arenas','From $134'),
('2027-01-22','7:30 PM','Radu Ratoi','Plaza Theatre','music',AA,'American Arenas','From $57'),
('2027-01-22','See listing','Three Dog Night','The Show at Agua Caliente','music',SK7,'Songkick',None),
('2027-01-23','2:00 PM','Hurricane Diane (matinee)','Dezart Performs Playhouse','film',AA,'American Arenas','From $131'),
('2027-01-23','7:00 PM','Hurricane Diane','Dezart Performs Playhouse','film',AA,'American Arenas','From $131'),
('2027-01-23','7:30 PM','Direct From Sweden: The Music of ABBA','Plaza Theatre','music',AA,'American Arenas','From $76'),
('2027-01-23','7:30 PM','Evita','Palm Canyon Theatre','film',AA,'American Arenas','From $134'),
('2027-01-23','See listing','Train','PGA West','music',SK7,'Songkick',None),
('2027-01-23','See listing','Tommy James and The Shondells','The Show at Agua Caliente','music',SK7,'Songkick',None),
('2027-01-24','See listing','Rosanne Cash and John Leventhal','Plaza Theatre','music',SK7,'Songkick',None),
('2027-01-28','See listing','Sixtiesmania','Plaza Theatre','music',SK7,'Songkick',None),
('2027-01-29','See listing','Jefferson Starship, Atlanta Rhythm Section, Firefall and Pure Prairie League','The Show at Agua Caliente','music',SK7,'Songkick',None),
('2027-01-29','See listing','John Lloyd Young','Plaza Theatre','music',SK7,'Songkick',None),
('2027-01-30','See listing',"Stayin' Alive: The Ultimate Bee Gees Show",'Plaza Theatre','music',SK7,'Songkick',None),
('2027-01-30','See listing','Tierney Sutton, Trey Henry, Mitchel Forman and Larry Koonse','Palm Springs Cultural Center','music',SK7,'Songkick',None)]
for d,t,n,v,c,u,s,p in P: A('ps',d,t,n,v,c,u,s,p)
for d,t,o,p in [('2026-12-27','3:00 PM','Ontario Reign','From $27'),('2026-12-31','5:00 PM','San Diego Gulls','From $27'),('2027-01-08','7:00 PM','Henderson Silver Knights','From $22'),
 ('2027-01-09','6:00 PM','Henderson Silver Knights','From $27'),('2027-01-13','7:00 PM','Calgary Wranglers','From $25'),('2027-01-17','5:00 PM','San Diego Gulls','From $20'),('2027-01-23','6:00 PM','Bakersfield Condors','From $26')]:
    A('ps',d,t,'Coachella Valley Firebirds vs '+o,'Acrisure Arena','sports',AAV,'American Arenas',p,sp='hockey')
for d,t,o,p in [('2026-12-30','7:00 PM','Memphis Hustle','From $34'),('2027-01-12','7:00 PM','Salt Lake City Stars','From $27'),('2027-01-14','7:00 PM','Santa Cruz Warriors','From $30'),
 ('2027-01-26','7:00 PM','Texas Legends','From $32'),('2027-01-27','7:00 PM','Valley Suns','From $24'),('2027-01-29','7:00 PM','Memphis Hustle','From $36'),('2027-01-31','3:00 PM','Oklahoma City Blue','From $36')]:
    A('ps',d,t,'Coachella Valley Lakers vs '+o,'Acrisure Arena','sports',AAV,'American Arenas',p,sp='basketball')
A('ps','2027-01-14','6pm-10pm','Palm Springs VillageFest','Palm Canyon Drive','markets','https://www.fairsandfestivals.net/events/details/2027-city-of-palm-springs-winter-villagefest','Fairs and Festivals','Free admission',
  desc='Weekly Thursday night street fair on Palm Canyon Drive with artisans, food and music.')
A('ps','2026-12-26','9:30am to 4pm',"Tattoo Mark's Estate Sale",'Estate sale, La Quinta 92253','estate','https://www.estatesales.net/CA/La-Quinta/92253/5183160','EstateSales.net',end='2026-12-27')

CAPS={'sac':400,'fre':400,'ps':450}
report={}
for k in ['sac','fre','ps']:
    doc=json.load(open(f'{S}/{k}.json'))
    before=len(doc['events'])
    vmap={v['name']:v for v in doc['venues']}
    events=[e for e in doc['events'] if max(e['d'],e.get('end',e['d']))>=TODAY and e['d']<=MAXD]
    past=before-len(events)
    keys={}
    def vk(v): return norm(v).replace('starlet room at ','')
    for e in events:
        d0=datetime.date.fromisoformat(e['d']); d1=datetime.date.fromisoformat(e.get('end',e['d']))
        while d0<=d1:
            keys.setdefault((vk(e['v']),d0.isoformat()),[]).append(norm(e['n'])); d0+=datetime.timedelta(days=1)
    added=0; newvenues=[]; dupes=0
    for e,nv in NEW[k]:
        if max(e['d'],e.get('end',e['d']))<TODAY: continue
        if e['v'] not in vmap:
            assert nv, (k,e['v'])
            lat,lng=TOWNS[nv['town']]; nv=dict(nv,lat=lat,lng=lng); doc['venues'].append(nv); vmap[nv['name']]=nv; newvenues.append(nv['name'])
        v=vmap[e['v']]
        nn=norm(e['n']); toks={w for w in nn.split() if len(w)>3}
        ex=keys.get((vk(e['v']),e['d']),[])
        if any(nn==x or nn in x or x in nn or (toks and len(toks & {w for w in x.split() if len(w)>3})>=max(1,min(2,len(toks)))) for x in ex):
            dupes+=1; continue
        e['id']=slug(f"{e['v']}-{e['d']}-{e['n']}")
        e['town']=v['town']; e['lat']=v['lat']; e['lng']=v['lng']
        assert '\u2014' not in json.dumps(e,ensure_ascii=False) and '--' not in e['n']
        events.append(e); keys.setdefault((vk(e['v']),e['d']),[]).append(nn); added+=1
    ids=set(); out=[]
    for e in sorted(events,key=lambda e:(e['d'],e['t'],e['n'])):
        if e['id'] in ids: continue
        ids.add(e['id']); out.append(e)
    out=out[:CAPS[k]]
    for e in out: assert all(x in e for x in ('town','lat','lng'))
    doc['events']=out
    doc['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    doc['window']={'from':TODAY,'to':TO}
    assert len(out)>=before/2
    json.dump(doc,open(f'{OUT}/{k}.json','w'),ensure_ascii=False)
    report[k]=dict(before=before,past_dropped=past,added=added,dupes=dupes,total=len(out),newvenues=newvenues,
      cats=dict(collections.Counter(e['c'] for e in out)))
print(json.dumps(report,indent=1,ensure_ascii=False))
