import json,re,datetime,sys
W='/home/claude/paseos/work/'
TODAY='2026-12-26'; TO='2027-01-25'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def load(f): return json.load(open(W+f))
def past(e): return (e.get('end') or e['d'])<TODAY
def add(doc,ev,added):
    vn={v['name']:v for v in doc['venues']}
    v=vn[ev['v']]
    ev.setdefault('town',v['town']);ev.setdefault('lat',v['lat']);ev.setdefault('lng',v['lng'])
    ev['id']=slug(ev['v']+'-'+ev['d']+'-'+ev['n'])
    for e in doc['events']:
        if e['v']==ev['v'] and e['d']==ev['d'] and (norm(e['n'])==norm(ev['n']) or norm(ev['n'])[:10] in norm(e['n']) or norm(e['n'])[:10] in norm(ev['n'])):
            return
    for k in list(ev):
        if ev[k] in (None,''): del ev[k]
    doc['events'].append(ev); added.append(ev)
def finish(doc,old_n,fn,added):
    doc['events']=[e for e in doc['events'] if not past(e)]
    doc['events'].sort(key=lambda e:(e['d'],e['n']))
    for e in doc['events']:
        assert all(k in e for k in ('id','d','t','n','v','c','u','s','town','lat','lng')),e
        for k,val in e.items():
            if isinstance(val,str): assert '\u2014' not in val and '--' not in val.replace('://',''),(k,val)
    assert len(doc['events'])<450
    doc['updatedAt']=now; doc['window']={'from':TODAY,'to':TO}
    json.dump(doc,open(W+fn,'w'),ensure_ascii=False)
    import collections
    print(fn,old_n,'->',len(doc['events']),'added',len(added),collections.Counter(e['c'] for e in doc['events']),collections.Counter(e['c'] for e in added))

# ATLANTA
a=load('atl.json'); n0=len(a['events']); added=[]
SFA='https://www.statefarmarena.com/Events'
def sfa(d,t,n,c,sp=None):
    add(a,dict(d=d,t=t,n=n,v='State Farm Arena',c=c,sp=sp,u=SFA,s='State Farm Arena'),added)
for d,t,opp in [('2027-02-01','7:00 PM','Washington Wizards'),('2027-02-05','7:00 PM','Boston Celtics'),('2027-02-07','3:00 PM','Denver Nuggets'),('2027-02-08','7:00 PM','Miami Heat'),('2027-02-10','7:00 PM','New Orleans Pelicans'),('2027-02-12','7:00 PM','Phoenix Suns'),('2027-02-14','1:00 PM','Sacramento Kings'),('2027-02-16','8:00 PM','Toronto Raptors')]:
    sfa(d,t,'Atlanta Hawks vs '+opp,'sports','basketball')
sfa('2027-02-13','7:00 PM','R&B Unplugged: Trey Songz, Mario, Lloyd, Pleasure P, Bobby V and J. Brown','music')
sfa('2027-02-15','7:30 PM','WWE Monday Night RAW','sports','other')
sfa('2027-02-19','7:30 PM','The LITuation Tour with Boosie and Webbie','music')
sfa('2027-02-27','7:30 PM',"Jaron 'Boots' Ennis vs Josh Kelly",'sports','other')
GS='https://www.gassouthdistrict.com/events/all'
def gs(v,d,t,n,c,sp=None,end=None):
    add(a,dict(d=d,end=end,t=t,n=n,v=v,c=c,sp=sp,u=GS,s='Gas South District'),added)
A,T,C='Gas South Arena','Gas South Theater','Gas South Convention Center'
gs(C,'2027-01-02','See listing','Dinosaur Adventure','family',end='2027-01-03')
gs(A,'2027-01-17','5:00 PM','Winter Jam 2027','music')
gs(C,'2027-01-30','See listing','Southeast Reptile Expo','family',end='2027-01-31')
gs(T,'2027-02-03','7:00 PM','Kim Soo Chan and Maria U.S. Tour','music')
gs(A,'2027-02-04','7:00 PM','Atlanta Vibe vs Columbus Fury','sports','volleyball')
gs(T,'2027-02-05','See listing','SHUCKED','film',end='2027-02-06')
gs(T,'2027-02-07','1:00 PM',"Elmo's Got The Moves!",'family')
gs(A,'2027-02-07','4:00 PM','Georgia Swarm vs Calgary Roughnecks','sports','lacrosse')
gs(T,'2027-02-08','7:30 PM','The Carole King and James Taylor Story','music')
gs(T,'2027-02-12','See listing','Firebird presented by Gwinnett Ballet Theatre','film',end='2027-02-13')
gs(A,'2027-02-12','See listing','Billy Strings','music',end='2027-02-13')
gs(T,'2027-02-14','6:00 PM','Chinmayi Sripada Live','music')
gs(A,'2027-02-15','1:10 PM','Atlanta Gladiators vs Savannah Ghost Pirates','sports','hockey')
gs(A,'2027-02-18','8:00 PM','FEID: Ferxxo The Green Star Tour 2027','music')
gs(A,'2027-02-19','7:00 PM','Atlanta Vibe vs NorCal Rumble','sports','volleyball')
gs(T,'2027-02-20','7:30 PM','Listen To Her Heart: The Tom Petty Experience','music')
gs(A,'2027-02-21','7:00 PM','Atlanta Vibe vs Columbus Fury','sports','volleyball')
gs(A,'2027-02-25','7:00 PM','Atlanta Vibe vs Vegas Thrill','sports','volleyball')
gs(A,'2027-02-26','7:30 PM','Georgia Swarm vs Toronto Rock','sports','lacrosse')
gs(A,'2027-02-27','7:00 PM','TobyMac with Jeremy Camp, Seph Schlueter and Katy Nichole: Hits Deep Tour','music')
gs(A,'2027-02-28','7:00 PM','Intocable: Texicano Tour 2027','music')
# estate sales
newv=[dict(name='Estate sale, Milton (30004)',url='https://www.estatesales.net/GA/Atlanta',kind='estate sale',town='Alpharetta',lat=34.0754,lng=-84.2941),
      dict(name='Gallery 63',url='https://www.estatesales.net/GA/Atlanta',kind='auction house',town='Buckhead',lat=33.8380,lng=-84.3790),
      dict(name='Estate sale, Norcross (30093)',url='https://www.estatesales.net/GA/Atlanta',kind='estate sale',town='Duluth',lat=34.0029,lng=-84.1446)]
names={v['name'] for v in a['venues']}
newvenues_a=[]
for v in newv:
    if v['name'] not in names: a['venues'].append(v); newvenues_a.append(v['name'])
ES='https://www.estatesales.net/GA/Atlanta'
add(a,dict(d='2026-12-26',end='2026-12-27',t='10:00 AM',n='Last Minute Sale in Milton',v='Estate sale, Milton (30004)',c='estate',desc='Two-day estate sale in Milton run by Life and Legacy Estate Sales.',u=ES,s='estatesales.net'),added)
add(a,dict(d='2026-12-30',t='11:00 AM',n='224th Jewelry Auction',v='Gallery 63',c='estate',desc='Jewelry auction held by Gallery 63 in Buckhead.',u=ES,s='estatesales.net'),added)
add(a,dict(d='2026-12-31',end='2027-01-02',t='9:00 AM',n='Brand New Jewelry, Purses and Accessories',v='Estate sale, Norcross (30093)',c='estate',desc='Sale of new jewelry, purses and accessories in Norcross on Dec 31 and Jan 2.',u=ES,s='estatesales.net'),added)
finish(a,n0,'atl_out.json',added); print('new venues',newvenues_a)

# ATHENS
b=load('ath.json'); n0=len(b['events']); added=[]
FW='https://www.40watt.com/schedule/'
def fw(d,t,n,p,c='music'):
    add(b,dict(d=d,t=t,n=n,v='40 Watt Club',c=c,p=p,u=FW,s='40 Watt Club'),added)
fw('2027-01-02','8:00 PM','Annual Post-Holiday Bash featuring Randall Bramblett','$35 door')
fw('2027-01-16','8:00 PM','Five Eight, Dead Eggs and The Grawks','$12 advance, $15 door')
fw('2027-01-21','8:00 PM','The Droptines with Landon Smith','$21 advance, $26 door')
fw('2027-01-27','8:00 PM','James McMurtry and The Martial Law Review with Bettysoo','$25 advance, $30 door')
fw('2027-02-03','7:30 PM','First Day, Frail and Cash Only Tony\'s','$19 advance, $23 door')
fw('2027-02-06','8:00 PM','Sons of Sailors: A Jimmy Buffett Tribute','$20 advance, $25 door')
fw('2027-02-08','8:00 PM','American Aquarium','$25 advance, $30 door')
fw('2027-05-01','8:00 PM','Fruit Bats','$30 advance, $35 door')
# fill times/prices on existing 40 Watt listings
info={'2026-12-30':('8:00 PM','$10'),'2026-12-31':('9:00 PM','$20 advance, $25 door'),'2027-01-09':('8:00 PM','$10 advance, $13 door'),'2027-01-15':('8:00 PM','$25 advance, $30 door'),'2027-01-29':('8:00 PM','$25 general seated, $35 reserved seated'),'2027-02-01':('8:00 PM','$20 advance, $25 door'),'2027-02-04':('8:00 PM','$26 advance, $31 door'),'2027-02-26':('7:00 PM','$45 advance, $50 door')}
upd=0
for e in b['events']:
    if e['v']=='40 Watt Club' and e['d'] in info and e['t']=='See listing':
        e['t'],pp=info[e['d']]; e.setdefault('p',pp); e['u']=FW; e['s']='40 Watt Club'; upd+=1
print('40 Watt updated',upd)
finish(b,n0,'ath_out.json',added)
