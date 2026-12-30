import json,re,datetime
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
FROM,TO='2026-12-30','2027-01-29'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
AA_B='https://americanarenas.com/venue/bell-auditorium/'
AA_I='https://americanarenas.com/venue/augusta-imperial-theatre/'
C50='https://concerts50.com/upcoming-concerts-in-georgia/augusta'
SYM='https://augustasymphony.com/wp-content/uploads/2026/05/fy27-calendar.pdf'
MIL='https://millertheateraugusta.com/event-genres/symphony/'
AA_J='https://americanarenas.com/venue/johnny-mercer-theatre/'
TG='https://theater.guide/venue/johnny-mercer-theatre/'
aug=[
('2027-01-23','8:00 PM','Jo Koy','Bell Auditorium','comedy','From $62',AA_B,'American Arenas'),
('2027-02-05','6:00 PM',"Sesame Street Live: Elmo's Got The Moves",'Bell Auditorium','family','From $63',AA_B,'American Arenas'),
('2027-02-18','7:30 PM','Clint Black','Bell Auditorium','music','From $81',AA_B,'American Arenas'),
('2027-02-28','2:00 PM',"Dr. Seuss's The Cat In The Hat",'Bell Auditorium','family','From $50',AA_B,'American Arenas'),
('2027-03-06','7:00 PM','Hudson Westbrook','Bell Auditorium','music','From $85',AA_B,'American Arenas'),
('2027-03-21','7:00 PM',"Josh Johnson's Comedy Band Camp",'Bell Auditorium','comedy','From $77',AA_B,'American Arenas'),
('2027-04-15','7:30 PM','Gary Owen','Bell Auditorium','comedy','From $88',AA_B,'American Arenas'),
('2027-04-24','6:00 PM',"Daniel In The Lions' Den",'Bell Auditorium','film','From $62',AA_B,'American Arenas'),
('2027-05-20','8:00 PM','Hannah Harper','Bell Auditorium','music','From $80',AA_B,'American Arenas'),
('2027-02-26','7:30 PM','Dear Evan Hansen','Imperial Theatre','film','From $66',AA_I,'American Arenas'),
('2027-02-27','7:30 PM','Dear Evan Hansen','Imperial Theatre','film','From $166',AA_I,'American Arenas'),
('2027-02-28','3:00 PM','Dear Evan Hansen','Imperial Theatre','film',None,AA_I,'American Arenas'),
('2027-01-08','7:00 PM','Arnez J','Miller Theater','comedy',None,C50,'Concerts50'),
('2027-01-09','4:00 PM','Cinderella (Ballet)','Miller Theater','family',None,C50,'Concerts50'),
('2027-01-14','7:30 PM','Augusta Symphony: Nat King Cole Songbook with Denzal Sinclaire','Miller Theater','music',None,C50,'Concerts50'),
('2027-01-23','7:30 PM','Tell Me Lies: Tribute To Fleetwood Mac','Miller Theater','music',None,C50,'Concerts50'),
('2027-01-28','6:30 PM','Candlelight: Tribute to Fleetwood Mac','Sacred Heart Cultural Center','music','$24',C50,'Concerts50'),
('2027-01-28','8:45 PM','Candlelight: Tribute to Dolly Parton','Sacred Heart Cultural Center','music','$22',C50,'Concerts50'),
('2027-01-30','7:30 PM','Augusta Symphony Gala: An Evening with Megan Hilty','Miller Theater','music',None,MIL,'Miller Theater'),
('2027-02-06','7:30 PM','The Carole King and James Taylor Story','Miller Theater','music',None,C50,'Concerts50'),
('2027-02-12','6:30 PM','Candlelight: The Lord of the Rings','Sacred Heart Cultural Center','music','$24',C50,'Concerts50'),
('2027-02-12','7:00 PM','The Liverpool Legends: Beatles Tribute','Miller Theater','music',None,C50,'Concerts50'),
('2027-02-12','8:45 PM','Candlelight: Tribute to Michael Jackson','Sacred Heart Cultural Center','music','$32',C50,'Concerts50'),
('2027-02-13','6:30 PM','Candlelight: The Best of Hans Zimmer','Sacred Heart Cultural Center','music','$32',C50,'Concerts50'),
('2027-02-13','8:45 PM',"Candlelight: Valentine's Day Special",'Sacred Heart Cultural Center','music','$22',C50,'Concerts50'),
('2027-02-25','6:30 PM','Candlelight: Disney Love Songs','Sacred Heart Cultural Center','music','$23',C50,'Concerts50'),
('2027-02-27','7:30 PM','Augusta Symphony: Classical Crossroads','Miller Theater','music',None,C50,'Concerts50'),
('2027-03-04','7:30 PM','Jennifer Holliday with the Augusta Symphony','Miller Theater','music',None,C50,'Concerts50'),
('2027-03-05','7:00 PM','Hairball','Miller Theater','music',None,C50,'Concerts50'),
('2027-03-11','7:00 PM','Marcus D. Wiley','Miller Theater','comedy',None,C50,'Concerts50'),
('2027-03-12','7:30 PM','Killer King Cash','Miller Theater','music',None,C50,'Concerts50'),
('2027-03-20','7:30 PM','Augusta Symphony: New Voices','Miller Theater','music',None,C50,'Concerts50'),
('2027-04-24','7:30 PM','Augusta Symphony: Symphonic Heroines','Miller Theater','music',None,C50,'Concerts50'),
('2027-05-08','7:30 PM',"Augusta Symphony: Mahler's Resurrection",'Miller Theater','music',None,C50,'Concerts50'),
]
sav=[
('2027-01-08','7:00 PM','United European Ballet: Snow White and the Seven Dwarfs','Johnny Mercer Theatre','family','From $71',AA_J,'American Arenas'),
('2027-01-22','7:00 PM','Killers of Kill Tony','Johnny Mercer Theatre','comedy','From $29',AA_J,'American Arenas'),
('2027-02-25','8:00 PM','Jason Isbell and the 400 Unit','Johnny Mercer Theatre','music','From $93',AA_J,'American Arenas'),
('2027-02-28','6:30 PM','Waitress','Johnny Mercer Theatre','film','From $71',AA_J,'American Arenas'),
('2027-03-04','7:00 PM','Jeff Dunham','Johnny Mercer Theatre','comedy','From $29',AA_J,'American Arenas'),
('2027-03-06','7:30 PM','The Rock Orchestra By Candlelight','Johnny Mercer Theatre','music','From $29',AA_J,'American Arenas'),
('2027-03-12','7:00 PM','Michael Blaustein','Johnny Mercer Theatre','comedy','From $61',AA_J,'American Arenas'),
('2027-03-18','7:30 PM','Neil deGrasse Tyson','Johnny Mercer Theatre','family','From $29',AA_J,'American Arenas'),
('2027-03-20','7:00 PM','Arnez J','Johnny Mercer Theatre','comedy','From $57',AA_J,'American Arenas'),
('2027-03-31','7:00 PM','World Ballet Company: The Sleeping Beauty','Johnny Mercer Theatre','family','From $105',AA_J,'American Arenas'),
('2027-04-01','7:30 PM','Tom Segura','Johnny Mercer Theatre','comedy','From $29',AA_J,'American Arenas'),
('2027-04-11','7:00 PM','John Crist','Johnny Mercer Theatre','comedy','From $29',AA_J,'American Arenas'),
('2027-04-23','8:00 PM','Legends of Laughter','Johnny Mercer Theatre','comedy','From $112',AA_J,'American Arenas'),
('2027-04-25','7:30 PM','Toy Factory Project','Johnny Mercer Theatre','music','From $93',AA_J,'American Arenas'),
('2027-05-01','7:00 PM','Jerry Seinfeld','Johnny Mercer Theatre','comedy','From $146',AA_J,'American Arenas'),
('2027-05-16','7:00 PM','Brad Williams','Johnny Mercer Theatre','comedy','From $56',AA_J,'American Arenas'),
('2027-05-21','7:00 PM','Mojo Brookzz','Johnny Mercer Theatre','comedy','From $29',AA_J,'American Arenas'),
('2027-05-22','8:00 PM','8Ball & MJG','Johnny Mercer Theatre','music','From $146',AA_J,'American Arenas'),
('2027-01-16','6:00 PM','Bingo Loco','Victory North','family',None,TG,'Theater Guide'),
('2027-03-06','6:00 PM','Shuler King','Victory North','comedy',None,TG,'Theater Guide'),
('2027-03-10','8:00 PM','Steve Hofstetter','Victory North','comedy',None,TG,'Theater Guide'),
('2027-04-01','6:00 PM','Disney On Ice: Magic In The Stars','Enmarket Arena','family',None,TG,'Theater Guide'),
]
for fn,new in [('sav.json',sav),('aug.json',aug)]:
    d=json.load(open(fn)); ev=d['events']; n0=len(ev)
    V={v['name']:v for v in d['venues']}
    ev=[e for e in ev if (e.get('end') or e['d'])>=FROM]
    added=0
    for (dt,t,n,v,c,p,u,s) in new:
        dup=False
        for e in ev:
            if e['v']==v and e['d']==dt:
                a,b=norm(e['n']),norm(n)
                if a==b or a in b or b in a or a[:10]==b[:10]: dup=True;break
        if dup: continue
        vv=V[v]
        e={'id':slug(f'{v} {dt} {n}'),'d':dt,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s,'town':vv['town'],'lat':vv['lat'],'lng':vv['lng']}
        if p: e['p']=p
        ev.append(e); added+=1
    # dedupe ids
    seen=set(); out=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['t'],e['n'])):
        if e['id'] in seen: continue
        seen.add(e['id']); out.append(e)
    assert all('town' in e and 'lat' in e and 'lng' in e for e in out)
    assert len(out)<450 and len(out)>=n0/2
    assert not any('\u2014' in json.dumps(e,ensure_ascii=False) or '--' in e['n'] for e in out)
    d['events']=out; d['updatedAt']=now; d['window']={'from':FROM,'to':TO}
    json.dump(d,open(fn.replace('.json','_out.json'),'w'),ensure_ascii=False)
    print(fn,n0,'->',len(out),'added',added)
