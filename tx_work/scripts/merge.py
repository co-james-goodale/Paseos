import json,re,sys,datetime
W='/home/claude/paseos/tx_work/'
TODAY='2026-12-27'; TO='2027-01-26'
TMFW='https://www.ticketmaster.com/discover/fort-worth?page=10'
ES='https://www.estatesales.net'
CI='https://communityimpact.com/keller-roanoke-northeast-fort-worth/events/check-out-6-events-in-keller-roanoke-north-fort-worth-in-december-january/'
TMAAC='https://www.ticketmaster.com/american-airlines-center-boletos-dallas/venue/98723?page=1'
TMARIAT='https://www.ticketmaster.com/venue/99330?page=1'
def E(d,t,n,v,c,u,s,sp=None,end=None,p=None,desc=None):
    e=dict(d=d,t=t,n=n,v=v,c=c,u=u,s=s)
    if sp:e['sp']=sp
    if end:e['end']=end
    if p:e['p']=p
    if desc:e['desc']=desc
    return e
dal_add=[
 E('2026-12-27','7:00 PM','LeMaire Lee','Punch Line Irving','comedy',TMFW,'Ticketmaster'),
 E('2026-12-27','7:20 PM','Cowboys vs. Jacksonville Jaguars','AT&T Stadium','sports',TMFW,'Ticketmaster',sp='football'),
 E('2026-12-29','7:30 PM','Comedy Allstars','Punch Line Irving','comedy',TMFW,'Ticketmaster'),
 E('2026-12-31','9:00 AM','Last Call Y\'all: New Year\'s Style Estate Sale','Estate sale, ZIP 75093','estate',ES+'/TX/Plano/75093/5197194','estatesales.net',end='2027-01-02',desc='Chickadee Lane Estate and Moving Sales runs a three day New Year sale in Plano, 9am to 4pm daily.'),
 E('2027-01-31','7:00 PM','Drunk Black History','Punch Line Irving','comedy',TMFW,'Ticketmaster'),
 E('2027-01-31','7:00 PM','Jay Pharoah','Arlington Improv','comedy',TMFW,'Ticketmaster'),
 E('2027-02-03','7:30 PM','Dezz White: No Further Questions','Punch Line Irving','comedy',TMFW,'Ticketmaster'),
 E('2027-02-03','8:00 PM','FLO: Therapy At The Club Tour','Toyota Music Factory','music',TMFW,'Ticketmaster'),
 E('2027-02-04','7:30 PM','Malik Elassal','Punch Line Irving','comedy',TMFW,'Ticketmaster'),
 E('2027-02-05','7:30 PM','Brian Cox','Texas Trust CU Theatre','film',TMFW,'Ticketmaster'),
 E('2027-02-27','5:30 PM','AMA Supercross','AT&T Stadium','sports',TMFW,'Ticketmaster',sp='other'),
 E('2027-02-27','8:00 PM','RuPaul\'s Drag Race Werq The World 2027 Tour','Toyota Music Factory','film',TMFW,'Ticketmaster'),
 E('2027-03-06','7:00 PM','Monster Jam','AT&T Stadium','family',TMFW,'Ticketmaster'),
 E('2027-03-19','8:00 PM','Cirque Alice','Texas Trust CU Theatre','family',TMFW,'Ticketmaster'),
 E('2027-03-26','7:00 PM','Nate Jackson: Miracle Baby','Toyota Music Factory','comedy',TMFW,'Ticketmaster'),
 E('2027-03-26','7:00 PM','The Thorn','Texas Trust CU Theatre','film',TMFW,'Ticketmaster'),
 E('2027-05-08','8:00 PM','Remi Wolf: The Mud Tour','Toyota Music Factory','music',TMFW,'Ticketmaster'),
 E('2027-05-22','6:00 PM','We Them Ones Comedy Tour','Texas Trust CU Theatre','comedy',TMFW,'Ticketmaster'),
 E('2027-06-03','7:30 PM','Stray Kids World Tour: RUN IT ARLINGTON','AT&T Stadium','music',TMFW,'Ticketmaster'),
 E('2027-07-13','5:30 PM','Fall Out Boy: Twilight Of The Punks','Globe Life Field','music',TMFW,'Ticketmaster'),
 E('2027-08-06','7:00 PM','Forrest Frank with Phil Wickham','AT&T Stadium','music',TMFW,'Ticketmaster'),
 E('2027-08-13','5:30 PM','Morgan Wallen with Hardy','AT&T Stadium','music',TMFW,'Ticketmaster'),
]
fw_add=[
 E('2026-12-27','9:00 AM','Yard Sale and Vintage Estate Sale','Estate sale, ZIP 76148','estate',ES+'/TX/Fort-Worth/76148/5198898','estatesales.net',end='2026-12-29',desc='Three Sisters runs a vintage estate and yard sale with bulk deals, 9am to 6pm daily.'),
 E('2026-12-27','1:30 PM','Stockyards Championship Rodeo','Cowtown Coliseum','sports',TMFW,'Ticketmaster',sp='other'),
 E('2026-12-31','9:00 PM','NYE Throwback with MISSION 5','The Pour Shack','music',CI,'Community Impact',p='Starting at $41.80'),
 E('2027-01-01','7:00 PM','Book Wreath Class','WheelCraft Studio','crafts',CI,'Community Impact',p='Starting at $40',desc='A two hour class making a wreath from folded book pages, for ages 16 and up.'),
 E('2027-01-07','7:00 PM','Singing Men of Texas Concert','225 Keller Parkway, Keller','music',CI,'Community Impact',p='Free',desc='A free evening concert by the Singing Men of Texas choir, with donations accepted.'),
 E('2027-01-09','9:00 AM','Come Draw Our Cars','DFW Car and Toy Museum','crafts',CI,'Community Impact',p='Free',desc='Bring a sketchbook and draw the classic cars on display at the museum.'),
 E('2027-01-10','11:00 AM','Ladies\' Mahjong and Pickleball Social','Texas Pickleball, Roanoke','sports',CI,'Community Impact',sp='pickleball',p='Starting at $44.99'),
 E('2027-01-15','7:30 PM','FWSSR: Best Of The West Ranch Rodeo','Ariat Arena','sports',TMFW,'Ticketmaster',sp='other'),
 E('2027-01-17','9:00 AM','Time Travel Half Marathon, 10K and 5K','751 Beach St, Fort Worth','sports',CI,'Community Impact',sp='other',p='Starting at $25.98'),
 E('2027-01-31','1:30 PM','Stockyards Championship Rodeo','Cowtown Coliseum','sports',TMFW,'Ticketmaster',sp='other'),
 E('2027-01-31','3:00 PM','Shrek: The Musical','Casa Manana','film',TMFW,'Ticketmaster'),
 E('2027-01-31','7:00 PM','Pop Divas','Casa Manana','music',TMFW,'Ticketmaster'),
 E('2027-02-02','7:30 PM','Pop Divas','Casa Manana','music',TMFW,'Ticketmaster'),
 E('2027-02-03','7:30 PM','Pop Divas','Casa Manana','music',TMFW,'Ticketmaster'),
 E('2027-02-18','7:30 PM','Bored Teachers: Is It Friday Yet?! Comedy Tour','Will Rogers Memorial Center','comedy',TMFW,'Ticketmaster'),
 E('2027-03-25','7:30 PM','Disney On Ice presents Spotlight Magic!','Ariat Arena','family',TMFW,'Ticketmaster'),
 E('2027-04-18','7:00 PM','Def Leppard and Goo Goo Dolls','Ariat Arena','music',TMFW,'Ticketmaster'),
 E('2027-04-30','7:00 PM','SpeedyCash.com 250','Texas Motor Speedway','sports',TMFW,'Ticketmaster',sp='other'),
 E('2027-05-01','2:30 PM','Andy\'s Frozen Custard 300','Texas Motor Speedway','sports',TMFW,'Ticketmaster',sp='other'),
 E('2027-05-02','2:30 PM','WURTH 400 presented by LIQUI MOLY','Texas Motor Speedway','sports',TMFW,'Ticketmaster',sp='other'),
 E('2027-05-08','7:45 PM','PBR World Finals','Cowtown Coliseum','sports',TMFW,'Ticketmaster',sp='other'),
]
new_venues={
 'dal':[dict(name='Estate sale, ZIP 75093',url=ES+'/TX/Plano/75093/5197194',kind='estate sale',town='Plano',lat=33.0198,lng=-96.6989)],
 'fw':[dict(name='Estate sale, ZIP 76148',url=ES+'/TX/Fort-Worth/76148/5198898',kind='estate sale',town='Keller',lat=32.9346,lng=-97.2297),
  dict(name='The Pour Shack',url=CI,kind='bar',town='Keller',lat=32.9340,lng=-97.2290),
  dict(name='WheelCraft Studio',url=CI,kind='studio',town='Keller',lat=32.9346,lng=-97.2297),
  dict(name='225 Keller Parkway, Keller',url=CI,kind='church',town='Keller',lat=32.9346,lng=-97.2297),
  dict(name='DFW Car and Toy Museum',url=CI,kind='museum',town='Keller',lat=32.9346,lng=-97.2297),
  dict(name='Texas Pickleball, Roanoke',url=CI,kind='sports facility',town='Keller',lat=32.9346,lng=-97.2297),
  dict(name='751 Beach St, Fort Worth',url=CI,kind='outdoor',town='Downtown Fort Worth',lat=32.7555,lng=-97.3308)],
}
def norm(s): return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def tok(s): return set(w for w in norm(s).split() if len(w)>2 and w not in('the','and','with','vs','tour','presents','live'))
def run(key,fn,adds):
    doc=json.load(open(W+fn))
    before=len(doc['events'])
    vmap={v['name']:v for v in doc['venues']}
    nv=[]
    for v in new_venues[key]:
        if v['name'] not in vmap: doc['venues'].append(v); vmap[v['name']]=v; nv.append(v['name'])
    ev=[e for e in doc['events'] if (e.get('end') or e['d'])>=TODAY]
    added=[]
    for a in adds:
        v=vmap[a['v']]
        dup=False
        for e in ev:
            if e['v']==a['v'] and e['d']==a['d'] and (tok(e['n'])&tok(a['n']) or norm(e['n'])==norm(a['n'])): dup=True;break
        if dup: continue
        a['id']=slug(f"{a['v']}-{a['d']}-{a['n']}")[:100]
        a['town']=v['town'];a['lat']=v['lat'];a['lng']=v['lng']
        ev.append(a);added.append(a['n'])
    ids=set();out=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['v'],e['n'])):
        if e['id'] in ids: continue
        ids.add(e['id']);out.append(e)
        assert all(k in e for k in('town','lat','lng')),e
    doc['events']=out
    doc['window']={'from':TODAY,'to':TO}
    doc['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    s=json.dumps(doc,ensure_ascii=False)
    assert '\u2014' not in s and '--' not in s.replace('://','')
    json.dump(doc,open(W+'out_'+fn,'w'),ensure_ascii=False)
    import collections
    print(key,before,'->',len(out),'added',len(added),added,'newvenues',nv)
    print(collections.Counter(e['c'] for e in out))
run('dal','dal.json',dal_add); run('fw','fw.json',fw_add)
