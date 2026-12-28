import json,re,datetime,sys
W='/home/claude/paseos/work/'
TODAY='2026-12-28'; TO='2027-01-27'; MAXD='2027-12-28'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def words(s): return {w for w in re.findall(r'[a-z0-9]+',s.lower()) if len(w)>3 and w not in ('with','tour','live','show','late','evening','jacksonville','symphony','pensacola','tallahassee','presents','world')}
TL='https://www.ticketmaster.com/discover/jacksonville?page=4'
LNS='https://www.livenation.com/venue/KovZpZAFkJlA/pensacola-saenger-theatre-events'
AEP='https://allevents.in/pensacola/festival'
add={'jax':[
 ('2027-01-23','10:00 AM','Jacksonville Urban Book Festival','James Weldon Johnson Park','family','Free','https://www.visitjacksonville.com/events/jacksonville-urban-book-festival-2/','Visit Jacksonville','A free downtown festival celebrating authors and books.'),
 ('2027-01-26','7:30 PM','The Sound of Music','Times-Union Center','film',None,TL,'Ticketmaster',None),
 ('2027-01-29','8:00 PM','Jo Koy: Koy Meets World Tour','VyStar Veterans Memorial Arena','comedy',None,TL,'Ticketmaster',None),
 ('2027-01-30','7:30 PM','Jacksonville Symphony: Tristan and Aida Suites','Times-Union Center','music',None,TL,'Ticketmaster',None),
 ('2027-01-30','7:30 PM','The Sound of Music','Times-Union Center','film',None,TL,'Ticketmaster',None),
 ('2027-01-31','1:00 PM','The Sound of Music','Times-Union Center','film',None,TL,'Ticketmaster',None),
 ('2027-01-31','6:30 PM','The Sound of Music (evening show)','Times-Union Center','film',None,TL,'Ticketmaster',None),
 ('2027-02-02','8:00 PM','Alan Walker','Five','music',None,TL,'Ticketmaster',None),
 ('2027-02-03','7:30 PM','Pirates of Penzance','Times-Union Center','film',None,TL,'Ticketmaster',None),
 ('2027-02-04','7:30 PM','Chris Botti','Florida Theatre','music',None,TL,'Ticketmaster',None),
 ('2027-02-06','7:00 PM','Greta Van Fleet: Into The Beginning','VyStar Veterans Memorial Arena','music',None,TL,'Ticketmaster',None),
 ('2027-02-06','7:00 PM','Jordan Jensen','Five','comedy',None,TL,'Ticketmaster',None),
 ('2027-02-06','7:30 PM','Jacksonville Symphony: John Williams and Steven Spielberg','Times-Union Center','music',None,TL,'Ticketmaster',None),
 ('2027-02-06','8:00 PM','Legends Of Laughter','Times-Union Center','comedy',None,TL,'Ticketmaster',None),
 ('2027-02-07','3:00 PM','Jacksonville Symphony: Mardi Gras from Preservation Hall','Times-Union Center','music',None,TL,'Ticketmaster',None),
 ('2027-02-10','8:00 PM','Hotboii','Decca Live','music',None,TL,'Ticketmaster',None),
 ('2027-02-11','7:00 PM','UniverSoul Circus','EverBank Stadium','family',None,TL,'Ticketmaster','The touring circus sets up in the lot east of the stadium.'),
 ('2027-02-20','7:00 PM','Braxton Keith with Carson Peters and Iron Mountain','Five','music',None,TL,'Ticketmaster',None),
 ('2027-02-20','12:00 PM','Hot Wheels Monster Trucks Live Color Bash','VyStar Veterans Memorial Arena','family',None,TL,'Ticketmaster',None),
 ('2027-02-25','7:00 PM','TobyMac with Jeremy Camp, Seph Schlueter and Katy Nichole','VyStar Veterans Memorial Arena','music',None,TL,'Ticketmaster',None),
 ('2027-02-26','7:00 PM','The Red Clay Strays','VyStar Veterans Memorial Arena','music',None,TL,'Ticketmaster',None),
 ('2027-03-05','8:00 PM','Gary Owen: No Hard Feelings Tour','Times-Union Center','comedy',None,TL,'Ticketmaster',None),
 ('2027-03-12','See listing','PBR Bull Riding','VyStar Veterans Memorial Arena','sports',None,TL,'Ticketmaster',None),
 ('2027-03-19','7:00 PM','Dusty Slay','Florida Theatre','comedy',None,TL,'Ticketmaster',None),
 ('2027-03-26','7:00 PM','Disney On Ice: Magic in the Stars','VyStar Veterans Memorial Arena','family',None,TL,'Ticketmaster',None),
 ('2027-03-27','8:00 PM','Josh Ross','Five','music',None,TL,'Ticketmaster',None),
 ('2027-03-27','8:00 PM','Brit Floyd','Florida Theatre','music',None,TL,'Ticketmaster',None),
 ('2027-04-13','7:30 PM','Alex Warren: Finding (More) Family On The Road','VyStar Veterans Memorial Arena','music',None,TL,'Ticketmaster',None),
 ('2027-04-16','8:00 PM','Fantasia, Anthony Hamilton and October London: The Love of Soul Tour','VyStar Veterans Memorial Arena','music',None,TL,'Ticketmaster',None),
 ('2027-04-23','9:45 PM','Mojo Brookzz: Outta Pocket Tour','Times-Union Center','comedy',None,TL,'Ticketmaster',None),
 ('2027-05-18','7:30 PM','The Outsiders','Times-Union Center','film',None,TL,'Ticketmaster',None),
 ('2027-05-21','8:00 PM','Katt Williams Live','VyStar Veterans Memorial Arena','comedy',None,TL,'Ticketmaster',None),
],'pns':[
 ('2026-12-31','7:00 PM',"2027 New Year's Eve Celebration",'Seville Quarter','music',None,AEP,'AllEvents Pensacola',None),
 ('2026-12-31','See listing',"Noon Years Eve Balloon Drop",'National Naval Aviation Museum','family',None,AEP,'AllEvents Pensacola','A midday countdown with a balloon drop for kids.'),
 ('2026-12-31','10:00 AM',"Noon Year's Eve Balloon Drop",'Kids Empire Pensacola','family',None,AEP,'AllEvents Pensacola',None),
 ('2026-12-31','See listing',"New Year's Eve on Pensacola Bay",'Nick\'s Boathouse','music',None,AEP,'AllEvents Pensacola',None),
]+[(d,t,n,'Pensacola Saenger Theatre',c,None,LNS,'Live Nation',None) for d,t,n,c in [
 ('2027-02-10','7:00 PM','An Evening with Larry the Cable Guy','comedy'),
 ('2027-02-14','7:30 PM','The Magic of Motown','music'),
 ('2027-02-17','7:30 PM','Celtic Angels Ireland','music'),
 ('2027-02-20','7:00 PM','Rodney Carrington','comedy'),
 ('2027-02-26','8:00 PM',"Henry Cho: It's What I Do",'comedy'),
 ('2027-03-16','7:30 PM','Herb Alpert and The Tijuana Brass','music'),
 ('2027-03-20','8:00 PM','Bianca Del Rio: It Gets Bitter','comedy'),
 ('2027-03-22','7:00 PM','Daniel Tosh: My First Farewell Tour','comedy'),
 ('2027-03-22','9:30 PM','Daniel Tosh: My First Farewell Tour (late show)','comedy'),
 ('2027-03-25','8:00 PM','Jo Koy: Koy Meets World Tour','comedy'),
 ('2027-03-26','8:00 PM','Jo Koy: Koy Meets World Tour','comedy'),
 ('2027-03-27','7:00 PM','Ari Matti: Here To Stay Tour','comedy'),
 ('2027-03-29','6:30 PM','Forever K-Pop','music'),
 ('2027-04-06','7:30 PM','The Amy Winehouse Band','music'),
 ('2027-04-08','7:30 PM','Blackberry Smoke: All Over The Road Tour 2027','music'),
 ('2027-04-10','7:00 PM','Michael Jackson: A Thrilling Tribute','music'),
 ('2027-04-14','7:30 PM','Jeff Arcuri: The Road Trip Tour','comedy'),
 ('2027-04-17','7:00 PM',"Jeff Allen: My Second 'Final' Farewell Tour",'comedy'),
 ('2027-04-25','7:00 PM','John Crist Live','comedy'),
 ('2027-05-01','7:00 PM','Dusty Slay: The Neighborhood Guy Tour','comedy'),
 ('2027-05-14','7:00 PM','Amber Autry: Happy Holler Tour','comedy'),
 ('2027-05-20','7:00 PM','Jamie MacDonald: Left It In The River Tour','comedy'),
 ('2027-06-12','8:00 PM','Nate Jackson: Miracle Baby','comedy'),
 ('2027-11-30','7:00 PM','Christmas with Chris Tomlin','music')]],
'tlh':[]}
newv={'jax':[{'name':'James Weldon Johnson Park','url':'https://www.visitjacksonville.com/events/jacksonville-urban-book-festival-2/','kind':'park','town':'Jacksonville','lat':30.3277,'lng':-81.6587}],
 'pns':[{'name':'National Naval Aviation Museum','url':AEP,'kind':'museum','town':'Pensacola','lat':30.3479,'lng':-87.3027},
        {'name':"Nick's Boathouse",'url':AEP,'kind':'restaurant','town':'Pensacola','lat':30.4086,'lng':-87.2190}],'tlh':[]}
area={'jax':'Jacksonville, FL','tlh':'Tallahassee, FL','pns':'Pensacola, FL'}
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
for k in ['jax','tlh','pns']:
    d=json.load(open(W+k+'.old.json'))
    vn={v['name']:v for v in d['venues']}
    added_v=[]
    for v in newv[k]:
        if v['name'] not in vn: d['venues'].append(v); vn[v['name']]=v; added_v.append(v['name'])
    old=d['events']
    ev=[e for e in old if (e.get('end') or e['d'])>=TODAY and e['d']<=MAXD]
    ids={e['id'] for e in ev}
    nadd=0
    for (dt,t,n,v,c,p,u,s,desc) in add[k]:
        if any(e['v']==v and e['d']==dt and (words(e['n'])&words(n)) for e in ev if e['id'] not in getattr(sys,'_new',set())):
            # dup with existing (only check pre-existing)
            if any(e['v']==v and e['d']==dt and (words(e['n'])&words(n)) for e in old): continue
        eid=slug(f'{v}-{dt}-{n}')
        if eid in ids: continue
        vv=vn[v]
        e={'id':eid,'d':dt,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s,'town':vv['town'],'lat':vv['lat'],'lng':vv['lng']}
        if c=='sports': e['sp']='other'
        if p: e['p']=p
        if desc: e['desc']=desc
        ev.append(e); ids.add(eid); nadd+=1
    for e in ev:
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None, e['id']
        for f in ('n','desc','v'):
            if f in e: e[f]=e[f].replace('\u2014',', ').replace('--',' ')
    ev.sort(key=lambda e:(e['d'],e['t']))
    assert len(ev)<450 and len(ev)>=len(old)/2
    out={'updatedAt':now,'window':{'from':TODAY,'to':TO},'area':area[k],'venues':d['venues'],'events':ev}
    json.dump(out,open(W+k+'.new.json','w'),ensure_ascii=False)
    import collections
    print(k,'old',len(old),'new',len(ev),'added',nadd,'dropped past',len(old)-(len(ev)-nadd),'newvenues',added_v)
    print(' ',dict(collections.Counter(e['c'] for e in ev)))
