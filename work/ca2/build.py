import json,re,datetime,collections
TODAY='2026-12-29'; TO='2027-01-28'; MAXD='2027-12-29'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
CF='https://concertfix.com/concerts/sacramento-ca'; TMP='https://www.ticketmaster.com/punch-line-comedy-club-sacramento-tickets-sacramento/venue/229428?page=1'
TMG='https://www.ticketmaster.com/golden-1-center-tickets-sacramento/venue/229976?page=1'
AA='https://americanarenas.com/venue/acrisure-arena/'
C={'sac':[],'fre':[],'ps':[]}
def a(k,v,d,n,t,c,u,s,**kw): C[k].append(dict(v=v,d=d,n=n,t=t,c=c,u=u,s=s,**kw))
PL='Punch Line Sacramento'; LU='Laughs Unlimited'; RR='California State Railroad Museum'
for d,t,n,p in [('2026-12-29','7:30 PM','Sacramento Comedy Showcase','$34.00'),('2026-12-30','7:30 PM','Orion Levine','$40.00'),
  ('2026-12-31','7:00 PM','Last Laughs NYE Show: DJ Sandhu and Sydney Stigerts','$55.00'),('2027-01-01','7:30 PM','Francisco Ramos (Spanish Performance)','$40.00'),
  ('2027-01-02','7:00 PM','Francisco Ramos','$41.00'),('2027-01-03','7:00 PM','The Bad Parenting Comedy Tour','$33.00'),('2027-01-06','7:30 PM','Roast Battle Bay Area','$30.00'),
  ('2027-01-07','7:30 PM','Learnmore Jonasi','$42.00'),('2027-01-08','7:00 PM','Harland Williams','$50.00'),('2027-01-09','7:00 PM','Harland Williams','$53.00'),
  ('2027-01-10','7:00 PM','Johnny Taylor Jr.','$34.00'),('2027-01-12','7:30 PM','Sacramento Comedy Showcase','$28.00')]:
    a('sac',PL,d,n,t,'comedy',CF,'ConcertFix',p='From '+p)
a('sac',PL,'2027-01-10','Makeup and Mimosas: Drag Brunch with a Punch!','12:00 PM','comedy',CF,'ConcertFix',p='From $32.00')
for d,t,n in [('2027-01-13','7:30 PM','Ester Steinberg'),('2027-01-14','7:30 PM','Leslie Liao'),('2027-01-15','7:00 PM','Leslie Liao'),('2027-01-16','7:00 PM','Leslie Liao'),
  ('2027-01-16','3:30 PM','Sammy Obeid'),('2027-01-17','7:00 PM','Reg Thomas'),('2027-01-27','7:30 PM','Lance Woods'),('2027-01-29','7:00 PM','Maz Jobrani')]:
    a('sac',PL,d,n,t,'comedy',TMP,'Ticketmaster')
for d,t,n,p in [('2026-12-30','7:00 PM','The H8TED EIGHT','$28.00'),('2026-12-31','7:30 PM','NYE at Laughs Unlimited: Kalea McNeill','$67.00'),('2027-01-02','7:00 PM','Kalea McNeill','$38.00'),
  ('2027-01-03','7:00 PM','Ron Josol','$38.00'),('2027-01-05','7:00 PM','Tuesday Night Out','$27.00'),('2027-01-06','7:00 PM','Bad Decisions','$28.00'),('2027-01-07','7:00 PM','Jay Phillips','$78.00'),
  ('2027-01-08','7:00 PM','Mike Eshaq','$38.00'),('2027-01-09','7:00 PM','Mike Eshaq','$38.00'),('2027-01-15','7:00 PM','Mario Hodge','$55.00'),('2027-01-16','7:00 PM','Mario Hodge','$48.00'),
  ('2027-01-19','7:00 PM','Tuesday Night Out','$27.00'),('2027-01-28','7:00 PM','Hilarious Gente','$27.00'),('2027-01-29','7:00 PM','Keon Polee','$38.00')]:
    a('sac',LU,d,n,t,'comedy',CF,'ConcertFix',p='From '+p)
for v,d,t,n,p,c in [('Ace of Spades','2026-12-31','8:00 PM','Cozy Worldwide: 90s/2000s Hip Hop and R&B Party',None,'music'),("Harlow's",'2026-12-31','9:00 PM',"Club Necromancy: A Goth New Year's Eve",None,'music'),
  ('Channel 24','2027-01-01','8:00 PM','Lord Huron','$97.00','music'),(RR,'2027-01-08','6:30 PM','Candlelight: The Best of Hans Zimmer','$96.00','music'),(RR,'2027-01-08','8:45 PM','Candlelight: Tribute to Fleetwood Mac','$94.00','music'),
  ('Ace of Spades','2027-01-08','9:00 PM','The Taylor Party','$44.00','music'),(RR,'2027-01-09','6:30 PM',"Candlelight: Vivaldi's Four Seasons",'$96.00','music'),('Old Ironsides','2027-01-10','6:30 PM','Dan Kelly','$55.00','music'),
  ("Harlow's",'2027-01-10','8:00 PM','The Swirlies','$95.00','music'),('Channel 24','2027-01-14','7:00 PM','Amber Autry','$54.00','music'),('Ace of Spades','2027-01-14','7:00 PM','AJ McLean','$78.00','music'),
  (RR,'2027-01-15','6:30 PM','Candlelight: From Bach to the Beatles','$94.00','music'),("Harlow's",'2027-01-16','6:30 PM','Irishpalooza 14','$61.00','music'),('The Guild Theater','2027-01-16','7:00 PM','Candlelight: Tribute to Michael Jackson','$98.00','music'),
  ('Ace of Spades','2027-01-16','7:00 PM','2000s Rave','$35.00','music'),('Channel 24','2027-01-16','8:00 PM','Ryan Hamilton','$144.00','comedy'),("Starlet Room at Harlow's",'2027-01-16','8:00 PM','Alex Lucero Band','$167.00','music'),
  ('Golden 1 Center','2027-01-16','8:00 PM','Gabriel Iglesias','$46.00','comedy'),('SAFE Credit Union Performing Arts Center','2027-01-25','7:30 PM','The Legend of Korra in Concert','$35.00','music')]:
    kw={'p':'From '+p} if p else {}
    a('sac',v,d,n,t,c,CF,'ConcertFix',**kw)
a('sac','Golden 1 Center','2026-12-29','Sacramento Kings vs. Philadelphia 76ers','7:00 PM','sports',TMG,'Ticketmaster',sp='basketball')
a('sac','Golden 1 Center','2026-12-31','Sacramento Kings vs. Brooklyn Nets','3:00 PM','sports',TMG,'Ticketmaster',sp='basketball')
a('sac','Golden 1 Center','2027-01-03','Stockton Kings vs. Austin Spurs','3:00 PM','sports',TMG,'Ticketmaster',sp='basketball',desc='NBA G League game played at Golden 1 Center.')
a('sac','Golden 1 Center','2027-02-04','Sacramento Kings vs. Minnesota Timberwolves','7:00 PM','sports',TMG,'Ticketmaster',sp='basketball')
a('sac','Golden 1 Center','2027-02-05','Don Omar: The Last King World Tour','8:00 PM','music',TMG,'Ticketmaster')
a('sac','Golden 1 Center','2027-02-06','Sacramento Kings vs. Phoenix Suns','7:00 PM','sports',TMG,'Ticketmaster',sp='basketball')
a('sac','Golden 1 Center','2027-02-07','Sacramento Kings vs. Houston Rockets','7:30 PM','sports',TMG,'Ticketmaster',sp='basketball')
a('sac','Golden 1 Center','2027-02-11','Disney On Ice presents Jump In!','7:00 PM','family',TMG,'Ticketmaster',end='2027-02-14')
# Fresno
G='The Grand 1401'; AE='AllEvents'
for d,t,n in [('2027-01-08','6:15 PM','Candlelight: Coldplay vs. Imagine Dragons'),('2027-01-08','8:30 PM','Candlelight: Tribute to Juan Gabriel on Strings'),('2027-01-15','6:15 PM','Candlelight: Tribute to Adele'),('2027-01-15','8:30 PM','Candlelight: The Best of Joe Hisaishi')]:
    a('fre',G,d,n,t,'music','https://allevents.in/fresno/concerts','AllEvents')
a('fre',G,'2027-02-12','Candlelight: Disney Love Songs','6:15 PM','music','https://allevents.in/fresno/candlelight-disney-love-songs/2700031317063421',AE,p='USD 45 to 70')
a('fre','Rainbow Ballroom','2027-01-09','DJ Pauly D','8:00 PM','music','https://allevents.in/fresno/dj-pauly-d-fresno-ca/80002475384662',AE)
a('fre','Tower Theatre','2027-01-14','Tommy Castro and The Painkillers','8:00 PM','music','https://americanarenas.com/venue/tower-theatre-lounge/','American Arenas',p='From $48',desc='Blues rock band in the Tower Theatre Lounge.')
a('fre','Tower Theatre','2027-01-09','Ari Matti','7:00 PM','comedy','https://theater.guide/venue/tower-theatre-fresno/','Theater Guide',p='From $47')
a('fre','Tower Theatre','2027-02-27','Big Jay Oakerson','6:00 PM','comedy','https://theater.guide/venue/tower-theatre-fresno/','Theater Guide',p='From $46')
a('fre','Saroyan Theatre','2027-01-30','Be Like Blippi','2:00 PM','family','https://theater.guide/venue/tower-theatre-fresno/','Theater Guide')
a('fre','Saroyan Theatre','2027-02-02','Jersey Boys','7:30 PM','film','https://theater.guide/venue/tower-theatre-fresno/','Theater Guide')
a('fre','Warnors Theatre','2027-02-05','Tig Notaro','7:30 PM','comedy','https://theater.guide/venue/tower-theatre-fresno/','Theater Guide')
a('fre','Saroyan Theatre','2027-02-11','Tom Segura','8:00 PM','comedy','https://theater.guide/venue/tower-theatre-fresno/','Theater Guide')
a('fre','Warnors Theatre','2027-02-12','Dwight Yoakam','7:30 PM','music','https://allevents.in/fresno/dwight-yoakam/2300031303043935',AE)
a('fre','Save Mart Center','2027-02-11','Don Omar','See listing','music','https://app.songkick.com/concerts/43286725-don-omar-at-save-mart-center','Songkick')
a('fre','Save Mart Center','2027-02-25','Yuridia','8:00 PM','music','https://allevents.in/fresno/yuridia/2300030689509237',AE)
a('fre','Fulton 55','2027-01-23','24th Annual Jurassic Rock Jam','7:00 PM','music','https://allevents.in/fresno/24th-annual-jurassic-rock-jam-to-benefit-donovans-disease/100001998283948081',AE,p='USD 27')
a('fre',"Strummer's",'2027-01-26','Merkules','8:00 PM','music','https://allevents.in/fresno/merkules/2300031009979733',AE)
# Palm Springs
for d,t,n,p,sp in [('2027-01-08','7:00 PM','Coachella Valley Firebirds vs. Henderson Silver Knights','From $21','hockey'),('2027-01-09','6:00 PM','Coachella Valley Firebirds vs. Henderson Silver Knights','From $29','hockey'),
  ('2027-01-12','7:00 PM','Coachella Valley Lakers vs. Salt Lake City Stars','From $30','basketball'),('2027-01-13','7:00 PM','Coachella Valley Firebirds vs. Calgary Wranglers','From $25','hockey'),
  ('2027-01-14','7:00 PM','Coachella Valley Lakers vs. Santa Cruz Warriors','From $30','basketball'),('2027-01-17','5:00 PM','Coachella Valley Firebirds vs. San Diego Gulls','From $18','hockey'),
  ('2027-01-23','6:00 PM','Coachella Valley Firebirds vs. Bakersfield Condors','From $26','hockey'),('2027-01-26','7:00 PM','Coachella Valley Lakers vs. Texas Legends','From $32','basketball'),
  ('2027-01-27','7:00 PM','Coachella Valley Lakers vs. Valley Suns','From $22','basketball'),('2027-01-29','7:00 PM','Coachella Valley Lakers vs. Memphis Hustle','From $36','basketball'),
  ('2027-01-31','3:00 PM','Coachella Valley Lakers vs. Oklahoma City Blue','From $36','basketball'),('2027-02-02','7:00 PM','Coachella Valley Lakers vs. Oklahoma City Blue','From $24','basketball'),
  ('2027-02-03','7:00 PM','Coachella Valley Firebirds vs. Tucson Roadrunners','From $18','hockey')]:
    a('ps','Acrisure Arena',d,n,t,'sports',AA,'American Arenas',p=p,sp=sp)
SK='https://songkick.com/venues/1129-mccallum-theatre-for-the-performing-arts'
for d,n in [('2026-12-31','Michael Feinstein'),('2027-01-09','Bang On A Can All-Stars'),('2027-01-15','Jake Shimabukuro'),('2027-01-19','Jesse Cook')]:
    a('ps','McCallum Theatre',d,n,'See listing','music',SK,'Songkick')
a('ps','McCallum Theatre','2027-01-10','Jeffrey Siegel','3:00 PM','music','https://www.tickpick.com/buy-jeffrey-siegel-tickets-mccallum-theatre-1-10-27-3pm/7952796/','TickPick',p='start at $69')
a('ps','McCallum Theatre','2027-01-08','Neil Berg Rock and Roll','8:00 PM','music','https://www.tickpick.com/buy-neil-berg-rock-roll-tickets-mccallum-theatre-1-8-27-8pm/7942406/','TickPick',p='start at $135')

lim={'sac':400,'fre':400,'ps':450}
def toks(n): return set(w for w in slug(n).split('-') if len(w)>3 and w not in ('with','presents','tribute','candlelight','the','vs','coachella','valley','sacramento','fresno','comedy','show'))
for key in C:
    d=json.load(open(f'{key}_old.json')); oldn=len(d['events'])
    vm={v['name']:v for v in d['venues']}
    ex=collections.defaultdict(list)
    for e in d['events']: ex[(e['v'],e['d'])].append(e['n'])
    added=[]
    for e in C[key]:
        assert e['v'] in vm,(key,e['v'])
        names=ex[(e['v'],e['d'])]
        if any(slug(x)==slug(e['n']) or (toks(x)&toks(e['n'])) for x in names): continue
        v=vm[e['v']]; e.update(town=v['town'],lat=v['lat'],lng=v['lng'],id=slug(f"{e['v']} {e['d']} {e['n']}"))
        added.append(e); ex[(e['v'],e['d'])].append(e['n'])
    ev=d['events']+added; out=[]; seen=set()
    for e in ev:
        if e.get('end',e['d'])<TODAY or e['d']>MAXD: continue
        k=(e['v'].lower(),e['d'],slug(e['n']))
        if k in seen: continue
        seen.add(k)
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None, e
        for f in ('n','desc','p','t','v'):
            if f in e: e[f]=e[f].replace('\u2014',', ').replace('\u2013','-').replace('--',', ')
        out.append(e)
    out.sort(key=lambda e:(e['d'],e['n']))
    if len(out)>lim[key]:
        win=[e for e in out if e['d']<=TO]; far=[e for e in out if e['d']>TO]
        out=win+far[:lim[key]-len(win)]
    d.update(updatedAt=now,window={'from':TODAY,'to':TO},events=out)
    json.dump(d,open(f'{key}_new.json','w'),ensure_ascii=False)
    print(key,oldn,'->',len(out),'added',len(added),[ (e['d'],e['n']) for e in added])
    print('  ',dict(collections.Counter(e['c'] for e in out)))
    assert len(out)>=oldn/2
    s=json.dumps(d,ensure_ascii=False); assert '\u2014' not in s and '--' not in s
