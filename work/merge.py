import json,re,math,sys
from datetime import datetime,timezone
d=json.load(open('hou_old.json'))
T='2027-01-02'
ev=[e for e in d['events'] if (e.get('end') or e['d'])>=T]
venues=d['venues']; vn={v['name']:v for v in venues}
towns={'Downtown':(29.7604,-95.3698),'Midtown':(29.7425,-95.3780),'Montrose':(29.7470,-95.3910),'Heights':(29.7980,-95.3980),'Museum District':(29.7210,-95.3900),'EaDo':(29.7520,-95.3500),'Galleria':(29.7390,-95.4630),'NRG Park':(29.6847,-95.4107),'The Woodlands':(30.1658,-95.4613),'Katy':(29.7858,-95.8245),'Sugar Land':(29.6197,-95.6349),'Pearland':(29.5636,-95.2860),'Kemah':(29.5427,-95.0205)}
def nearest(lat,lng): return min(towns,key=lambda t:(towns[t][0]-lat)**2+((towns[t][1]-lng)*math.cos(math.radians(lat)))**2)
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower().replace('&','and'))).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
ES='https://www.estatesales.net/TX/'
SK='https://www.songkick.com/venues/492-cynthia-woods-mitchell-pavilion'
TG='https://theater.guide/venue/the-riot-comedy-club-at-rudyards-pub/'
new=[
 dict(d='2027-01-02',t='10:00 AM',n='Cypress Estate Sale: Thomasville, Silver and Collectibles',v='Privately Listed Sale (Cypress 77429)',c='estate',u=ES+'Cypress/77429/5201571',s='EstateSales.NET',town='Katy',nv=('estate',None)),
 dict(d='2026-12-31',end='2027-01-04',t='See listing',n='Vintage Decor and More in Kingwood',v='Wall 2 Wall Liquidations (Kingwood 77345)',c='estate',u=ES+'Kingwood/77345/5202003',s='EstateSales.NET',town='The Woodlands',desc='Online estate auction of vintage decor from a Kingwood home, closing the evening of Jan. 4.',nv=('estate',None)),
 dict(d='2026-12-18',end='2027-01-06',t='See listing',n='Magnolia Gun Collector and Enthusiast Online Auction',v='Caring Transitions (Magnolia 77354)',c='estate',u=ES+'Magnolia/77354/5196606',s='EstateSales.NET',town='The Woodlands'),
 dict(d='2027-01-08',end='2027-01-10',t='7:00 AM',n='Huge Shop Clean Out and Semi-Retirement Sale',v='Dc Collectibles (Dayton 77535)',c='estate',u=ES+'Dayton/77535/5201883',s='EstateSales.NET',town=nearest(30.0466,-94.8852),nv=('estate',None)),
 dict(d='2027-01-08',end='2027-01-09',t='8:00 AM',n='New Year Timeless Treasures and Woodworking Tools',v='Tender Transitions (Katy 77450)',c='estate',u=ES+'Katy/77450/5201229',s='EstateSales.NET',town='Katy',nv=('estate',None)),
 dict(d='2027-01-18',t='See listing',n='MLK Unity Parade',v='Downtown Houston',c='family',u='https://www.visithoustontexas.com/blog/post/your-guide-to-january/',s='Visit Houston',town='Downtown',desc='Annual Martin Luther King Jr. Day parade through downtown Houston.'),
 dict(d='2027-01-16',t='See listing',n='4th Annual Mix-MATCH: A Mixed Arts Festival',v='MATCH',c='crafts',u='https://www.visithoustontexas.com/blog/post/your-guide-to-january/',s='Visit Houston',town='Midtown'),
]
for dt,n in [('2027-04-03','Turnpike Troubadours with Ryan Bingham'),('2027-05-07','A Perfect Circle and The Cult'),('2027-05-08','Deftones with Knocked Loose'),('2027-06-13','Papa Roach with Ice Nine Kills and Ninth Key'),('2027-06-18','Matchbox Twenty and The Wallflowers')]:
  new.append(dict(d=dt,t='See listing',n=n,v='Cynthia Woods Mitchell Pavilion',c='music',u=SK,s='Songkick'))
for dt,t,n,v,c in [('2027-01-06','7:30 PM','Joselito DaPuppet','Punch Line Houston','comedy'),('2027-01-07','7:30 PM','Matt Bergman','Punch Line Houston','comedy'),('2027-01-08','7:00 PM','Luke Severeid','Punch Line Houston','comedy'),('2027-01-08','7:30 PM',"Chris D'Elia",'Houston Improv','comedy'),('2027-01-10','7:00 PM','Funky Dineva','Punch Line Houston','comedy'),('2027-01-12','7:30 PM','Don McMillan','Houston Improv','comedy'),('2027-01-13','7:30 PM','Will Loden','Punch Line Houston','comedy'),('2027-01-14','7:30 PM','Brian Bates','Houston Improv','comedy'),('2027-01-14','7:30 PM','Erin Cholakian','Punch Line Houston','comedy'),('2027-01-15','7:00 PM','Janeane Garofalo','Punch Line Houston','comedy'),('2027-01-15','7:30 PM','Godfrey','Houston Improv','comedy'),('2027-01-15','9:30 PM','Female Dads Tour','Punch Line Houston','comedy'),('2027-01-16','7:00 PM','Aaron Chen','House of Blues Houston','comedy'),('2027-01-16','9:30 PM','Comedy Allstars','Punch Line Houston','comedy')]:
  new.append(dict(d=dt,t=t,n=n,v=v,c=c,u=TG,s='Theater Guide'))
def dup(e):
  for x in ev:
    if x['d']==e['d'] and (x['v']==e['v'] or norm(x['v'])[:8]==norm(e['v'])[:8]):
      a,b=norm(x['n']),norm(e['n'])
      if a[:10] in b or b[:10] in a or a[:12]==b[:12]: return x
  return None
added=[];newv=[]
for e in new:
  nv=e.pop('nv',None)
  x=dup(e)
  if x: print('DUP',e['d'],e['n'],'~',x['n']); continue
  if e['v'] in vn:
    V=vn[e['v']]; e['town'],e['lat'],e['lng']=V['town'],V['lat'],V['lng']
  else:
    tw=e.get('town')
    if not tw: print('NOVENUE',e['v']); continue
    e['lat'],e['lng']=towns[tw]
    V=dict(name=e['v'],url=e['u'],kind=nv[0] if nv else 'venue',town=tw,lat=e['lat'],lng=e['lng'])
    venues.append(V); vn[e['v']]=V; newv.append(e['v'])
  e['id']=slug(e['v']+'-'+e['d']+'-'+e['n'])
  ev.append(e); added.append(e)
  print('ADD',e['d'],e['n'],e['town'])
ids=set()
for e in ev: assert e['id'] not in ids; ids.add(e['id']); assert 'lat' in e and 'town' in e
ev.sort(key=lambda e:(e['d'],e['t'],e['n']))
print('total',len(ev),'added',len(added),'newvenues',newv)
import copy
chk=[{k:v for k,v in e.items() if k!='u'} for e in ev]
txt=json.dumps(chk,ensure_ascii=False)
assert '\u2014' not in txt and '--' not in txt and '\u2013' not in txt
d['events']=ev; d['venues']=venues
d['updatedAt']=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
d['window']={'from':T,'to':'2027-02-01'}; d['area']='Houston, TX'
json.dump(d,open('hou_new.json','w'))
from collections import Counter; print(Counter(e['c'] for e in ev))
