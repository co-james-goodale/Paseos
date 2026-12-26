import json,re,datetime,collections,sys
B='/home/claude/paseos/refresh-2026-12-26/job4/'
ES='EstateSales.net'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
SKJ='https://songkick.com/metro-areas/24578-us-jacksonville/2027'
AAJ='https://americanarenas.com/city/jacksonville-events/january/'
ESJ='https://www.estatesales.net/FL/Jacksonville'
SKT='https://tickets.songkick.com/metro-areas/1159-us-tallahassee'
EST='https://www.estatesales.net/FL/Tallahassee'
ESP='https://www.estatesales.net/FL/Pensacola'
AAV='https://americanarenas.com/venue/vinyl-music-hall/'
SKV='https://songkick.com/venues/624876-vinyl-music-hall'
# (d,end,t,n,v,c,extra,u,s)
cand={'jax':[
('2026-12-26','2026-12-28','9:00 AM','Avondale Estate Sale','Avondale estate sale (32205)','estate',{'desc':'Three day estate sale by B. Langston\'s, 9 AM to 4 PM.'},ESJ,ES),
('2026-12-26','2026-12-28','9:00 AM','Water Front World Golf Village Estate Sale','St. Augustine estate sale (32092)','estate',{'desc':'Three day estate sale by B. Langston\'s, 9 AM to 4 PM.'},ESJ,ES),
('2026-12-27',None,'3:15 PM','Weekly Estate Auction','Jacksonville estate sale (32254)','estate',{'desc':'Weekly estate auction run by The Auction Spot.'},ESJ,ES),
('2027-01-01','2027-01-03','9:00 AM','China Cat Fort Caroline Estate Sale','Jacksonville estate sale (32225)','estate',{},ESJ,ES),
('2027-01-07','2027-01-09','9:00 AM','China Cat Jacksonville Beach Estate Sale (by appointment)','Jacksonville Beach estate sale (32250)','estate',{},ESJ,ES),
('2027-01-07','2027-01-09','9:00 AM','Historic Avondale Bungalow Estate Sale','Avondale estate sale (32205)','estate',{'desc':'Three day estate sale by The Regal Estate Sale, 9 AM to 5 PM.'},ESJ,ES),
('2027-01-01',None,'See listing','After the Fact','Island Girl Cigar Bar','music',{},SKJ,'Songkick'),
('2027-01-02',None,'See listing','Goldpine','Cafe Eleven','music',{},SKJ,'Songkick'),
('2027-01-03',None,'See listing','Goldpine','Blue Jay Listening Room','music',{},SKJ,'Songkick'),
('2027-01-05',None,'See listing','Carolyn Wonderland','Cafe Eleven','music',{},SKJ,'Songkick'),
('2027-01-06',None,'See listing','Lynch Mob with George Lynch and Terry Ilous','Cafe Eleven','music',{},SKJ,'Songkick'),
('2027-01-06',None,'See listing','Keep Flying with Nonsense','Sarbez','music',{},SKJ,'Songkick'),
('2027-01-07',None,'See listing','Chuck Prophet','Blue Jay Listening Room','music',{},SKJ,'Songkick'),
('2027-01-07',None,'See listing','Seth David','Myth Nightclub','music',{},SKJ,'Songkick'),
('2027-01-07',None,'See listing','Donna the Buffalo and Cyril Neville','Ponte Vedra Concert Hall','music',{},SKJ,'Songkick'),
('2027-01-09',None,'See listing','95 South and friends','The Live Bar','music',{},SKJ,'Songkick'),
('2027-01-09',None,'See listing','David Wilcox','Cafe Eleven','music',{},SKJ,'Songkick'),
('2027-01-09',None,'10:00 PM','Bradeazy','Decca Live','music',{},AAJ,'American Arenas'),
('2027-01-09',None,'2:00 PM',"New Year's Throwdown 2027",'The Albatross','music',{},AAJ,'American Arenas'),
('2027-01-10',None,'See listing','Danny Gokey','Ponte Vedra Concert Hall','music',{},SKJ,'Songkick'),
('2027-01-10',None,'See listing','Twanguero','Buckman Bridge Unitarian Universalist Church','music',{},SKJ,'Songkick'),
('2027-01-10',None,'See listing','The Knives','Jack Rabbits','music',{},SKJ,'Songkick'),
('2027-01-10',None,'See listing','GOLDEN: A K-Pop Kids Party','Five','family',{},SKJ,'Songkick'),
('2027-01-10',None,'See listing','Kevn Kinney','Blue Jay Listening Room','music',{},SKJ,'Songkick'),
('2027-01-11',None,'7:30 PM','Bachman-Turner Overdrive','Florida Theatre','music',{},AAJ,'American Arenas'),
('2027-01-11',None,'See listing','Carbon Leaf','Cafe Eleven','music',{},SKJ,'Songkick'),
('2027-01-12',None,'7:30 PM','Pink Martini','Florida Theatre','music',{},AAJ,'American Arenas'),
('2027-01-12',None,'7:00 PM','Arythmia','Jack Rabbits','music',{},AAJ,'American Arenas'),
('2027-01-13',None,'See listing','Judy Collins and Livingston Taylor','Ponte Vedra Concert Hall','music',{},SKJ,'Songkick'),
('2027-01-13',None,'See listing','House of Hamill','Cafe Eleven','music',{},SKJ,'Songkick'),
('2027-01-13',None,'See listing','Lexi Long','The Walrus','music',{},SKJ,'Songkick'),
('2027-01-14',None,'See listing','Sister Hazel','Ponte Vedra Concert Hall','music',{},SKJ,'Songkick'),
('2027-01-14',None,'See listing','The String Cheese Incident','Florida Theatre','music',{},SKJ,'Songkick'),
('2027-01-14',None,'See listing','Shakedown Citi','Cafe Eleven','music',{},SKJ,'Songkick'),
('2027-01-14',None,'See listing','Jonathan Scales Fourchestra','Blue Jay Listening Room','music',{},SKJ,'Songkick'),
('2027-01-01',None,'8:30 AM','New Year, New Me','Decca Live','music',{},AAJ,'American Arenas'),
('2027-01-02',None,'10:00 PM','Sullivan King','Decca Live','music',{},AAJ,'American Arenas'),
('2027-01-07',None,'7:00 PM','Jacksonville Dolphins vs Lipscomb','Swisher Gym','sports',{'sp':'basketball'},AAJ,'American Arenas'),
('2027-01-07',None,'7:00 PM','North Florida Ospreys vs Bellarmine','UNF Arena','sports',{'sp':'basketball'},AAJ,'American Arenas'),
('2027-01-09',None,'2:00 PM','North Florida Ospreys vs Lipscomb','UNF Arena','sports',{'sp':'basketball'},AAJ,'American Arenas'),
('2027-01-09',None,'6:00 PM','Jacksonville Dolphins vs Bellarmine','Swisher Gym','sports',{'sp':'basketball'},AAJ,'American Arenas'),
('2027-01-09',None,'7:00 PM','Jacksonville Icemen vs Orlando Solar Bears','VyStar Veterans Memorial Arena','sports',{'sp':'hockey'},AAJ,'American Arenas'),
('2027-01-08',None,'7:15 PM','Crystal Marie Denha','The Comedy Zone Jacksonville','comedy',{},AAJ,'American Arenas'),
('2027-01-09',None,'7:00 PM','Crystal Marie Denha','The Comedy Zone Jacksonville','comedy',{},AAJ,'American Arenas'),
('2027-01-09',None,'9:30 PM','Crystal Marie Denha (late show)','The Comedy Zone Jacksonville','comedy',{},AAJ,'American Arenas'),
('2027-01-08',None,'7:30 PM',"Jacksonville Symphony: Elgar's Cello Concerto and Second Symphony",'Times-Union Center','music',{},AAJ,'American Arenas'),
('2027-01-09',None,'7:30 PM',"Jacksonville Symphony: Elgar's Cello Concerto and Second Symphony",'Times-Union Center','music',{},AAJ,'American Arenas'),
('2027-01-08',None,'8:00 PM','House of Heavy','The Albatross','music',{},AAJ,'American Arenas'),
('2027-01-10',None,'3:00 PM','Snow White and the Seven Dwarfs (ballet)','Times-Union Center','film',{},AAJ,'American Arenas'),
],'tlh':[
('2027-02-04','2027-02-06','1:00 PM','Warehouse Estate Sale','Thomasville estate sale (31792)','estate',{'desc':'Three day warehouse sale by Callaway Corner\'s Estate Sale Company, 1 PM to 6 PM.'},EST,ES),
('2026-12-31',None,'See listing','Lamont Landers','Cascades Park','music',{},SKT,'Songkick'),
('2027-01-07',None,'See listing','El Jumbotron with Pineapple Tuesday','926 Bar and Grill','music',{},SKT,'Songkick'),
('2027-01-12',None,'See listing','Duane Betts','The Moon','music',{},SKT,'Songkick'),
('2027-01-14',None,'See listing','Shenandoah','The Moon','music',{},SKT,'Songkick'),
('2027-02-04',None,'See listing','Billy Dean','The Moon','music',{},SKT,'Songkick'),
('2027-02-07',None,'See listing','Beyond Creation','Potbellys','music',{},SKT,'Songkick'),
('2027-02-07',None,'See listing','Tab Benoit','The Moon','music',{},SKT,'Songkick'),
('2027-02-11',None,'See listing','As I Lay Dying','Potbellys','music',{},SKT,'Songkick'),
('2027-02-13',None,'See listing','Derrick Dove and The Peacekeepers','American Legion Sauls-Bridges Post 13','music',{},SKT,'Songkick'),
('2027-02-15',None,'See listing','Jeffrey Lewis','The Bark','music',{},SKT,'Songkick'),
('2027-02-18',None,'See listing','Jim Gaffigan','Donald L. Tucker Civic Center','comedy',{},SKT,'Songkick'),
('2027-02-19',None,'See listing','Marty Stuart','The Moon','music',{},SKT,'Songkick'),
('2027-02-20',None,'See listing','Blake Whiten','The Moon','music',{},SKT,'Songkick'),
('2027-02-23',None,'See listing','Dusty Gannon and the Agonal Gasps with The March Violets','926 Bar and Grill','music',{},SKT,'Songkick'),
],'pns':[
('2027-01-14','2027-01-16','4:00 PM','Liveakos Winter Downsizing Estate Sale','Pensacola estate sale (32503)','estate',{'desc':'Three day downsizing estate sale, 4 PM to 7 PM.'},ESP,ES),
('2027-01-10',None,'8:00 PM','A Bobby Nsenga Experience','Vinyl Music Hall','music',{},AAV,'American Arenas'),
('2027-02-20',None,'8:00 PM','Hollowolf: Sleep Token Tribute','Vinyl Music Hall','music',{},AAV,'American Arenas'),
('2027-02-27',None,'8:00 PM','Lettuce','Vinyl Music Hall','music',{},AAV,'American Arenas'),
('2027-03-01',None,'7:00 PM','Drive-By Truckers with Brown Horse','Vinyl Music Hall','music',{},SKV,'Songkick'),
('2027-03-07',None,'8:00 PM','The Movement and Mike Love','Vinyl Music Hall','music',{},AAV,'American Arenas'),
('2027-03-21',None,'7:00 PM','All Them Witches','Vinyl Music Hall','music',{},AAV,'American Arenas'),
]}
TOWNC={'Jacksonville Beach':(30.2947,-81.3931)}
newven={'jax':[{'name':'Jacksonville Beach estate sale (32250)','url':'https://www.estatesales.net','kind':'estate sale','town':'Jacksonville Beach','lat':30.2947,'lng':-81.3931}],'tlh':[],'pns':[]}
win={'jax':('America/New_York'),'tlh':'America/New_York','pns':'America/Chicago'}
today='2026-12-26'; to='2027-01-25'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def key(s): return re.sub(r'[^a-z0-9]','',s.lower())
rep={}
for f in ['jax','tlh','pns']:
    d=json.load(open(B+f+'.json'))
    before=len(d['events'])
    vn={v['name']:v for v in d['venues']}
    added_v=[]
    for v in newven[f]:
        if v['name'] not in vn: d['venues'].append(v); vn[v['name']]=v; added_v.append(v['name'])
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=today]
    past=before-len(ev)
    seen=collections.defaultdict(list)
    for e in ev: seen[(e['v'],e['d'])].append(key(e['n']))
    added=0
    for (dd,end,t,n,v,c,ex,u,s) in cand[f]:
        if v not in vn: print('MISSING VENUE',f,v); sys.exit(1)
        k=key(n); first=k[:8]
        if any(first in x or x[:8] in k for x in seen[(v,dd)]):
            # duplicate; if late show, compare exact
            if 'late' in k and not any('late' in x for x in seen[(v,dd)]): pass
            else: continue
        ve=vn[v]
        e={'id':slug(f"{v}-{dd}-{n}"),'d':dd,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s,'town':ve['town'],'lat':ve['lat'],'lng':ve['lng']}
        if end: e['end']=end
        e.update(ex)
        ev.append(e); seen[(v,dd)].append(k); added+=1
    # Jaguars time fix
    for e in ev:
        if e['id']=='everbank-stadium-2027-01-02-jacksonville-jaguars-vs-washington-commanders': e['t']='4:30 PM'
    ids=set(); out=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['t'],e['n'])):
        if e['id'] in ids: continue
        ids.add(e['id']); out.append(e)
    assert len(out)<450 and all('town' in e and 'lat' in e and 'lng' in e for e in out)
    assert not any('\u2014' in json.dumps(e,ensure_ascii=False) or '--' in json.dumps(e) for e in out)
    d['events']=out; d['updatedAt']=now; d['window']={'from':today,'to':to}
    json.dump(d,open(B+f+'.out.json','w'),ensure_ascii=False)
    print(f,'before',before,'past dropped',past,'added',added,'total',len(out),'newvenues',added_v,dict(collections.Counter(e['c'] for e in out)))
