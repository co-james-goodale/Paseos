import json,re,datetime,sys,os
W=sys.argv[1]
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
FROM,TO='2027-01-02','2027-02-01'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower().replace('&','and'))).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower().replace('&','and'))
AAH='https://americanarenas.com/city/huntsville-events/january/'
AAM='https://americanarenas.com/city/montgomery-events/'
AAMF='https://americanarenas.com/city/montgomery-events/february/'
AAG='https://americanarenas.com/venue/garrett-coliseum/'
AAMB='https://americanarenas.com/city/mobile-events/february/'
SK='https://songkick.com/metro-areas/15744-us-montgomery'
BG='https://beachguide.com/gulf-shores/events'
ES='https://www.estatesales.net'
A='American Arenas'
P='Von Braun Center Propst Arena'; L='Levity Live Huntsville'; MM='Mars Music Hall'; CH='Von Braun Center Mark C. Smith Concert Hall'
H=lambda a,b: f'Huntsville Havoc vs. {b}'
# (d,t,n,v,c,sp,p,u,s,end,desc)
hsv=[
('2027-01-03','5:00 PM',H(0,'Athens Rock Lobsters'),P,'sports','hockey','From $13',AAH,A),
('2027-01-08','7:00 PM',H(0,'Evansville Thunderbolts'),P,'sports','hockey','From $20',AAH,A),
('2027-01-09','7:00 PM',H(0,'Evansville Thunderbolts'),P,'sports','hockey','From $20',AAH,A),
('2027-01-15','7:00 PM',H(0,'Athens Rock Lobsters'),P,'sports','hockey','From $21',AAH,A),
('2027-01-16','7:00 PM',H(0,'Athens Rock Lobsters'),P,'sports','hockey','From $22',AAH,A),
('2027-01-08','7:00 PM','Marcus D. Wiley',L,'comedy',None,'From $72',AAH,A),
('2027-01-09','6:30 PM','Marcus D. Wiley',L,'comedy',None,'From $72',AAH,A),
('2027-01-09','8:45 PM','Marcus D. Wiley (late show)',L,'comedy',None,'From $72',AAH,A),
('2027-01-10','6:00 PM','Marcus D. Wiley',L,'comedy',None,'From $72',AAH,A),
('2027-01-08','7:30 PM','Elvis Birthday Concert: David Lee & Grey Galloway',MM,'music',None,'From $72',AAH,A),
('2027-01-09','7:30 PM','Brett Carlisle and The Mason Jar Prophets',MM,'music',None,'From $17',AAH,A),
('2027-01-09','8:00 PM','Orchestra Noir',CH,'music',None,'From $114',AAH,A),
('2027-01-10','3:00 PM','Bored Teachers Comedy Tour',MM,'comedy',None,'From $77',AAH,A),
('2027-01-10','7:00 PM','Matt Rife',P,'comedy',None,'From $47',AAH,A),
('2027-01-14','7:00 PM',"Pat O'Neill",L,'comedy',None,'From $130',AAH,A),
('2027-01-15','10:00 AM','Huntsville Boat Show','Von Braun Center East Hall','family',None,'From $34',AAH,A),
('2027-01-15','7:00 PM','Rob Schneider',L,'comedy',None,'From $176',AAH,A),
('2027-01-15','7:30 PM','Mania: The ABBA Tribute',MM,'music',None,'From $64',AAH,A),
('2027-01-16','6:30 PM','Rob Schneider',L,'comedy',None,'From $175',AAH,A),
('2027-01-16','7:30 PM','Huntsville Symphony Orchestra',CH,'music',None,None,AAH,A),
('2027-01-17','3:00 PM','The Harlem Globetrotters',P,'sports','basketball',None,AAH,A),
]
AD='Dunn-Oliver Acadome'; MP='Montgomery Performing Arts Centre'; GC='Garrett Coliseum'; ASF='Alabama Shakespeare Festival'
ASU=lambda o: f'Alabama State Hornets vs. {o}'
mgm=[
('2027-01-02','3:00 PM',ASU('Mississippi State Bulldogs'),AD,'sports','basketball','From $47',AAM,A),
('2027-01-04','7:00 PM',ASU('Arkansas-Pine Bluff Golden Lions'),AD,'sports','basketball','From $47',AAM,A),
('2027-01-23','3:00 PM',ASU('Prairie View A&M Panthers'),AD,'sports','basketball','From $38',AAM,A),
('2027-01-25','6:30 PM',ASU('Texas Southern Tigers'),AD,'sports','basketball','From $38',AAM,A),
('2027-02-06','3:00 PM',ASU('Southern Jaguars'),AD,'sports','basketball','From $38',AAMF,A),
('2027-02-08','3:00 PM',ASU('Grambling State Tigers'),AD,'sports','basketball','From $38',AAMF,A),
('2027-02-20','3:00 PM',ASU('Florida A&M Rattlers'),AD,'sports','basketball','From $38',AAMF,A),
('2027-02-27','3:00 PM',ASU('Alabama A&M Bulldogs'),AD,'sports','basketball','From $38',AAMF,A),
('2027-01-07','7:30 PM','Bored Teachers Comedy Tour',MP,'comedy',None,'From $64',AAM,A),
('2027-01-09','6:00 PM','New Year New Vibes: Joe & Stokley',MP,'music',None,'From $144',AAM,A),
('2027-01-13','7:30 PM','Bachman-Turner Overdrive',MP,'music',None,'From $96',AAM,A),
('2027-01-16','1:00 PM','Monster X Tour',GC,'sports','other','From $53',AAG,A),
('2027-01-16','7:00 PM','Monster X Tour (evening)',GC,'sports','other','From $50',AAG,A),
('2027-01-16','7:00 PM','Mojo Brookzz',MP,'comedy',None,'From $49',AAM,A),
('2027-01-16','9:45 PM','Mojo Brookzz (late show)',MP,'comedy',None,'From $25',AAM,A),
('2027-01-20','7:00 PM','Swan Lake: Symphony of Lights',MP,'film',None,'From $79',AAM,A),
('2027-01-23','3:00 PM','Menopause The Musical',MP,'film',None,'From $61',AAM,A),
('2027-01-29','7:00 PM','Extreme Dwarfanators Wrestling',GC,'sports','other','From $76',AAG,A),
('2027-01-29','7:30 PM',"Black Jacket Symphony: Michael Jackson's Thriller",MP,'music',None,'From $85',AAM,A),
('2027-02-02','7:00 PM','The Harlem Globetrotters',GC,'sports','basketball','From $47',AAG,A),
('2027-02-06','2:00 PM',"Sesame Street Live: Elmo's Got The Moves",MP,'family',None,'From $61',AAMF,A),
('2027-02-11','7:00 PM','All Night Long: Chester Gregory Sings Lionel Richie',ASF,'music',None,'From $61',AAMF,A),
('2027-02-12','7:00 PM','All Night Long: Chester Gregory Sings Lionel Richie',ASF,'music',None,'From $61',AAMF,A),
('2027-02-13','2:00 PM','All Night Long: Chester Gregory Sings Lionel Richie (matinee)',ASF,'music',None,'From $61',AAMF,A),
('2027-02-13','7:00 PM','All Night Long: Chester Gregory Sings Lionel Richie',ASF,'music',None,'From $61',AAMF,A),
('2027-02-14','2:00 PM','All Night Long: Chester Gregory Sings Lionel Richie',ASF,'music',None,'From $61',AAMF,A),
('2027-02-12','7:30 PM','Randy Rogers Band',MP,'music',None,'From $53',AAMF,A),
('2027-02-20','6:00 PM','Gaither Vocal Band','Frazer United Methodist Church','music',None,'From $79',AAMF,A),
('2027-02-20','8:00 PM','Henry Cho',MP,'comedy',None,'From $75',AAMF,A),
('2027-02-25','7:00 PM','One Voice: The Marian Anderson Musical',ASF,'film',None,'From $61',AAMF,A),
('2027-02-26','7:00 PM','One Voice: The Marian Anderson Musical',ASF,'film',None,'From $61',AAMF,A),
('2027-02-27','2:00 PM','One Voice: The Marian Anderson Musical (matinee)',ASF,'film',None,'From $61',AAMF,A),
('2027-02-27','7:00 PM','One Voice: The Marian Anderson Musical',ASF,'film',None,'From $61',AAMF,A),
('2027-02-26','8:00 PM','Legacy: A Pink Floyd Show, performed by The Harry Waters Band',MP,'music',None,'From $98',AAMF,A),
('2027-03-19','7:00 PM','SLE Rodeo',GC,'sports','other','From $47',AAG,A),
('2027-03-20','1:00 PM','SLE Rodeo (matinee)',GC,'sports','other','From $47',AAG,A),
('2027-03-20','7:00 PM','SLE Rodeo',GC,'sports','other','From $47',AAG,A),
('2027-03-21','2:00 PM','SLE Rodeo',GC,'sports','other','From $32',AAG,A),
('2027-01-17','See listing','Makes My Blood Dance','The Bottom Bar & Grill','music',None,None,SK,'Songkick'),
('2027-01-21','See listing','Electric Blue Yonder','Capri Theatre','music',None,None,SK,'Songkick'),
('2027-01-26','See listing','Adam Ezra Group','Capri Theatre','music',None,None,SK,'Songkick'),
('2027-02-13','See listing','Ginuwine','Wind Creek Wetumpka','music',None,None,SK,'Songkick'),
('2027-02-23','See listing','Eli Lev','The NewSouth Bookstore','music',None,None,SK,'Songkick'),
('2027-01-07','8:00 AM','Starting 2027 With a WOW! Designer, Luxury, House Full Estate Sale','Estate sale, Montgomery','estate',None,None,ES+'/AL/Montgomery/36117/5201898','EstateSales.net','2027-01-08'),
('2027-01-14','9:00 AM','HCM Estate Sales: First Sale of 2027','Estate sale, Montgomery','estate',None,None,ES+'/AL/Montgomery/36109/5202288','EstateSales.net','2027-01-15'),
]
SA='Saenger Theatre'; SKc='Soul Kitchen'; MC='Mitchell Center'; CV='Arthur R. Outlaw Mobile Convention Center'; MW='The Merry Widow'
USA=lambda o: f'South Alabama Jaguars vs. {o}'
mob=[
('2027-01-08','7:30 PM','Bee Gees NOW','OWA Theater','music',None,None,BG,'Beachguide','2027-01-10'),
('2027-01-30','See listing','Big Beach Marathon','The Hangout','sports','other',None,BG,'Beachguide','2027-01-31'),
('2027-02-02','8:00 PM','Liam St. John',MW,'music',None,'From $39',AAMB,A),
('2027-02-03','7:00 PM',USA('Arkansas State Red Wolves'),MC,'sports','basketball','From $38',AAMB,A),
('2027-02-18','7:00 PM',USA('Troy Trojans'),MC,'sports','basketball','From $38',AAMB,A),
('2027-02-20','3:00 PM',USA("Louisiana-Lafayette Ragin' Cajuns"),MC,'sports','basketball','From $38',AAMB,A),
('2027-02-24','7:00 PM',USA('Louisiana-Monroe Warhawks'),MC,'sports','basketball','From $38',AAMB,A),
('2027-02-05','8:30 PM','The Bends',SKc,'music',None,'From $48',AAMB,A),
('2027-02-06','8:30 PM','The Wood Brothers',SKc,'music',None,'From $72',AAMB,A),
('2027-02-11','8:00 PM','Tab Benoit & Duane Betts',SA,'music',None,'From $66',AAMB,A),
('2027-02-12','10:00 AM','Gulf Coast RV Show',CV,'family',None,'From $24',AAMB,A,'2027-02-14'),
('2027-02-12','8:00 PM','8Ball & MJG',SA,'music',None,'From $157',AAMB,A),
('2027-02-13','7:30 PM',"Black Jacket Symphony: Michael Jackson's Thriller",SA,'music',None,'From $64',AAMB,A),
('2027-02-19','9:00 PM','KPOP Night',SKc,'music',None,'From $36',AAMB,A),
('2027-02-20','7:00 PM','Shuler King',SKc,'comedy',None,'From $53',AAMB,A),
('2027-02-23','8:00 PM','Sqwerv',MW,'music',None,'From $39',AAMB,A),
('2027-02-25','7:00 PM','Marcus D. Wiley',SA,'comedy',None,'From $52',AAMB,A),
('2027-02-26','9:30 PM','Hot In Herre: 2000s Dance Party',SKc,'music',None,'From $39',AAMB,A),
('2027-02-27','7:00 PM','Shelly Belly','Crescent Theater','comedy',None,'From $73',AAMB,A),
]
PLU='https://www.planomato.com/en/montgomery/kids'
MF='Montgomery Museum of Fine Arts'
mgm+=[
('2027-01-05','See listing','Drop-In Art Workshop (DRAW): Fireworks',MF,'family',None,'Free',PLU,'Planomato','2027-01-09','Free drop-in art making in the ArtWorks gallery, aimed at families with kids under 10.'),
('2027-01-05','See listing','Mini Makers',MF,'family',None,'Free',PLU,'Planomato',None,'Art making for ages 3 to 5 in the museum galleries.'),
('2027-01-12','See listing','Drop-In Art Workshop (DRAW): Flying Fish',MF,'family',None,'Free',PLU,'Planomato','2027-01-16','Free drop-in art inspired by the museum collection, aimed at kids under 10.'),
('2027-01-19','See listing','Drop-In Art Workshop (DRAW): Cardboard Snowy Owls',MF,'family',None,'Free',PLU,'Planomato','2027-01-23','Free drop-in craft building cardboard snowy owls.'),
('2027-01-26','See listing','Drop-In Art Workshop: Paper Stars',MF,'family',None,'Free',PLU,'Planomato','2027-01-31','Free drop-in paper star art for all ages.'),
]
cfg={'hsv':hsv,'mgm':mgm,'mob':mob}
stats={}
for f,new in cfg.items():
    d=json.load(open(f'{W}/{f}.json')); ev=d['events']; n0=len(ev)
    V={v['name']:v for v in d['venues']}
    ev=[e for e in ev if (e.get('end') or e['d'])>=FROM]
    npast=n0-len(ev); added=[]; skipped=[]; newv=[]
    for e in ev:
        if e['d']=='2027-02-18' and e['v']=='Dunn-Oliver Acadome' and 'Bethune' in e['n'] and e.get('t')=='See listing' and 'Lady' not in e['n']: e['t']='7:00 PM'
    for row in new:
        dt,t,n,v,c,sp,p,u,s=row[:9]; end=row[9] if len(row)>9 else None; desc=row[10] if len(row)>10 else None
        if v not in V and v=='Montgomery Museum of Fine Arts':
            nv={'name':v,'url':'https://mmfa.org/','kind':'museum','town':'Montgomery','lat':32.3792,'lng':-86.3077}
            d['venues'].append(nv); V[v]=nv; newv.append(v)
        if v not in V: raise SystemExit(f'{f}: unknown venue {v}')
        k=norm(n)
        dup=[e for e in ev if e['d']==dt and (e['v']==v or norm(e['v'])==norm(v)) and (norm(e['n'])==k or k in norm(e['n']) or norm(e['n']) in k)]
        # tighten: if two shows same day, require time match when both have time
        dup=[e for e in dup if not (e.get('t') and t and e['t']!=t and e['t']!='See listing' and t!='See listing')] if len(dup)>0 else dup
        if not dup:
            dup=[e for e in ev if e['d']==dt and e['v']==v and e['c']==c and t!='See listing' and e.get('t')==t]
        if dup:
            e=dup[0]
            if p and not e.get('p'): e['p']=p
            skipped.append(n); continue
        vv=V[v]
        e={'id':slug(f'{v}-{dt}-{n}'),'d':dt,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s,'town':vv['town'],'lat':vv['lat'],'lng':vv['lng']}
        if end: e['end']=end
        if desc: e['desc']=desc
        if sp: e['sp']=sp
        if p: e['p']=p
        ids={x['id'] for x in ev}
        while e['id'] in ids: e['id']+='-2'
        ev.append(e); added.append(n)
    ev.sort(key=lambda e:(e['d'],e.get('t',''),e['n']))
    for e in ev:
        for k in ('n','desc','v'):
            if k in e and e[k]: e[k]=e[k].replace('\u2014',', ').replace('--',', ')
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None, e['id']
    out={'updatedAt':now,'window':{'from':FROM,'to':TO},'area':d['area'],'venues':d['venues'],'events':ev}
    json.dump(out,open(f'{W}/{f}_out.json','w'),ensure_ascii=False,separators=(',',':'))
    print(f,'before',n0,'past dropped',npast,'added',len(added),'dup',len(skipped),'after',len(ev))
    print('  added:',added,'new venues',newv)
