import json,datetime,re,collections,sys
today='2026-12-29'; to='2027-01-28'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
AA='https://americanarenas.com/city/augusta-ga-events/february/'
AI='https://americanarenas.com/venue/augusta-imperial-theatre/'
AE='https://allevents.in/augusta'
CF='https://concertfix.com/concerts/savannah-ga'
GH='https://gosouthsavannah.com/things-to-do/events/hilton-head-sc-festivals.html'
ES='https://www.estatesales.net/SC/Aiken/29803/5199621'
# (d,end,t,n,v,c,sp,p,desc,u,s)
aug=[
('2026-12-31',None,'8:00 PM','Six South: Midnight at the Disco','The Partridge Inn','music',None,'USD 72','A disco themed New Year\'s Eve party on the Partridge Inn rooftop bar.',AE,'AllEvents'),
('2026-12-31',None,'8:00 PM','3rd Annual NYE Gala','Modjeska Augusta','music',None,'USD 25','A dressy New Year\'s Eve gala downtown on Broad Street.',AE,'AllEvents'),
('2026-12-31',None,'9:00 PM','New Year\'s Eve with Robin Dixon and the Midnight Moon','Thunder Road Bar and Grill','music',None,None,'Live band to ring in 2027 at Thunder Road.',AE,'AllEvents'),
('2026-12-31',None,'9:00 PM','DJ COCO: New Year\'s Eve at Off The Record','Off The Record','music',None,None,'A DJ countdown party on Broad Street.',AE,'AllEvents'),
('2026-12-31',None,'7:00 PM','New Year\'s Eve Party at Capri','Capri Lounge','music',None,None,None,AE,'AllEvents'),
('2026-12-31',None,'9:00 PM','Topgolf Augusta New Year\'s Eve 2027','Topgolf Augusta','family',None,'USD 350','A bay party with games and a midnight countdown at Topgolf.',AE,'AllEvents'),
('2027-01-09',None,'10:00 AM','AugustaCon Pop Culture Show','DoubleTree by Hilton Augusta','family',None,'USD 13 to 116','A pop culture convention with comics, cosplay, collectibles and guests.',AE,'AllEvents'),
('2027-01-10',None,'2:00 PM','Movies at the Miller: The NeverEnding Story','Miller Theater','film',None,'Free','A free big screen showing of the 1984 fantasy film.',AE,'AllEvents'),
('2027-01-22',None,'7:00 PM','Next Stop Comedy','Off The Record','comedy',None,None,'A stand up comedy night at the Broad Street bar.',AE,'AllEvents'),
('2027-02-06',None,'7:00 PM','Extreme Dwarfanators Wrestling','American Legion Richmond Post 63','sports','other','From $62','A high energy touring wrestling show.',AA,'American Arenas'),
('2027-02-06',None,'7:30 PM','The Carole King & James Taylor Story','Miller Theater','music',None,'From $95','A tribute concert to the songs of Carole King and James Taylor.',AA,'American Arenas'),
('2027-02-12',None,'7:00 PM','The Liverpool Legends: Beatles Tribute','Miller Theater','music',None,'From $94','A Beatles tribute band covers the hits from Hamburg to Abbey Road.',AA,'American Arenas'),
('2027-02-13',None,'8:00 PM','Raheem DeVaughn','Augusta Marriott','music',None,'USD 23 to 1,016','The R&B singer performs at the downtown Marriott.',AE,'AllEvents'),
('2027-02-18',None,'7:30 PM','Clint Black','Bell Auditorium','music',None,'From $81','The country hitmaker plays the Bell Auditorium.',AA,'American Arenas'),
('2027-02-23',None,'7:30 PM','The Low Dough Concert Series: Chris Young','Miller Theater','music',None,None,'Country star Chris Young plays an intimate show at the Miller.',AE,'AllEvents'),
('2027-02-25',None,'6:30 PM','Candlelight: Disney Love Songs','Sacred Heart Cultural Center','music',None,None,'A candlelit string concert of Disney love songs.',AE,'AllEvents'),
('2027-02-26','2027-02-28','7:30 PM','Dear Evan Hansen','Imperial Theatre','film',None,'From $66','The Tony winning musical tour comes to the Imperial for three shows.',AI,'American Arenas'),
('2027-02-27',None,'7:30 PM','Augusta Symphony: Classical Crossroads with Dirk Meyer','Miller Theater','music',None,'From $32','The Augusta Symphony and music director Dirk Meyer in a classical program.',AA,'American Arenas'),
('2027-02-27',None,'7:00 AM','Augusta Half Marathon, 10K and 5K','2500 Walton Way','sports','other',None,'Road races of three distances through Augusta.',AE,'AllEvents'),
('2027-02-28',None,'2:00 PM','Dr. Seuss\'s The Cat in the Hat','Bell Auditorium','family',None,'From $50','A stage version of the Dr. Seuss favorite for young kids.',AA,'American Arenas'),
('2026-12-28','2027-01-06','See listing','Woodside Through Time Online Estate Sale','Estate Sale (Aiken area)','estate',None,None,'Caring Transitions of Augusta runs an online estate sale of a Woodside home in Aiken, closing January 6.',ES,'estatesales.net'),
]
sav=[
('2027-01-14',None,'6:30 PM','Charlie Starr: Acoustic Tour 2027','Victory North','music',None,None,'The Blackberry Smoke frontman plays a solo acoustic set.','https://exploregeorgia.org/savannah/events/music-concerts/charlie-starr-acoustic-tour-2027','Explore Georgia'),
('2027-02-12',None,'8:00 PM','Love and Slow Jams: Keith Sweat, Tank, Ginuwine and H-Town','Enmarket Arena','music',None,'starting from $102.00','An R&B package tour with four headliners.',CF,'ConcertFix'),
('2027-02-13',None,'See listing','Voices of Gullah featuring A Taste of Gullah','Arts Center of Coastal Carolina','family',None,None,'Gullah food, music and arts as part of the island\'s Gullah Celebration.',GH,'GoSouthSavannah'),
('2027-02-18',None,'7:00 PM','The Last Revel','Nickel & Oak Lounge','music',None,'starting from $95.00','The Minnesota folk rock trio plays Nickel and Oak.',CF,'ConcertFix'),
('2027-02-19',None,'8:00 PM','Electric Avenue','Victory North','music',None,'starting from $58.00','An 80s tribute band dance night.',CF,'ConcertFix'),
('2027-02-22','2027-02-28','See listing','Hilton Head Seafood Festival','Various Hilton Head Island venues','family',None,None,'A week of seafood focused events across Hilton Head Island.',GH,'GoSouthSavannah'),
('2027-02-23',None,'7:00 PM','Congress The Band','Victory North','music',None,'starting from $55.00',None,CF,'ConcertFix'),
('2027-02-25',None,'7:00 PM','Treaty Oak Revival','Enmarket Arena','music',None,'starting from $92.00','The Texas country rock band headlines the arena.',CF,'ConcertFix'),
('2027-02-25',None,'8:00 PM','Jason Isbell and the 400 Unit','Johnny Mercer Theatre','music',None,'starting from $87.00','The Alabama songwriter and his band play the Johnny Mercer.',CF,'ConcertFix'),
('2027-02-26',None,'8:00 PM','Southern Culture on the Skids','Victory North','music',None,'starting from $56.00','The North Carolina roots rock band brings its party show.',CF,'ConcertFix'),
]
newven={'aug':[('Topgolf Augusta',None),('Augusta Marriott',None),('Off The Record',None)],'sav':[]}
res={}
for key,fn,adds in [('sav','sav.json',sav),('aug','aug.json',aug)]:
  d=json.load(open(fn)); before=len(d['events'])
  vn={v['name']:v for v in d['venues']}
  added_v=[]
  for name,spec in newven[key]:
    if name not in vn:
      assert spec, name
      u,k,t,la,ln=spec; v={'name':name,'url':u,'kind':k,'town':t,'lat':la,'lng':ln}; d['venues'].append(v); vn[name]=v; added_v.append(name)
  lim=(datetime.date(2026,12,29)+datetime.timedelta(days=365)).isoformat()
  ev=[e for e in d['events'] if (e.get('end') or e['d'])>=today and e['d']<=lim]
  dropped=before-len(ev)
  keys={(e['v'],e['d'],norm(e['n'])) for e in ev}
  dn=collections.defaultdict(list)
  for e in ev: dn[e['d']].append(norm(e['n']))
  ids={e['id'] for e in ev}; na=0; dup=[]
  for dd,end,t,n,v,c,sp,p,desc,u,s in adds:
    nn=norm(n)
    if (v,dd,nn) in keys or any(nn[:14] in x or x[:14] in nn for x in dn[dd]): dup.append(n); continue
    V=vn[v]; i=slug(v+'-'+dd+'-'+n)[:120]
    if i in ids: dup.append(n); continue
    e={'id':i,'d':dd,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s,'town':V['town'],'lat':V['lat'],'lng':V['lng']}
    if end: e['end']=end
    if sp: e['sp']=sp
    if p: e['p']=p
    if desc: assert len(desc)<=160; e['desc']=desc
    ev.append(e); ids.add(i); na+=1
  ev.sort(key=lambda e:(e['d'],e['n']))
  for e in ev:
    assert all(k in e for k in ('town','lat','lng','id','d','t','n','v','c','u','s')),e['id']
    for k,val in e.items():
      if isinstance(val,str) and k!='u': assert '\u2014' not in val and '--' not in val and '\u2013' not in val, (e['id'],k)
  assert len(ev)<450 and len(ev)>=before/2
  d['events']=ev; d['window']={'from':today,'to':to}
  d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
  json.dump(d,open(key+'_new.json','w'),ensure_ascii=False)
  print(key,'before',before,'dropped',dropped,'added',na,'total',len(ev),'newvenues',added_v,'dups',dup)
  print(dict(collections.Counter(e['c'] for e in ev)))
