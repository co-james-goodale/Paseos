import json,re,datetime,sys
TODAY='2026-12-29'; TO='2027-01-28'; MAXD='2027-12-29'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def mk(v,d,n,**k):
    e={'id':slug(f"{v} {d} {n}"),'d':d,'n':n,'v':v}; e.update(k); return e
BWW='BroadwayWorld'
new={'oc':[], 'sd':[]}
newv={'oc':[{'name':'Witte Lecture Hall','url':'https://www.pacificsymphony.org/shows','kind':'lecture hall','town':'Newport Beach','lat':33.6189,'lng':-117.9298}],
 'sd':[{'name':'Scripps Ranch Theatre','url':'https://www.broadwayworld.com/san-diego/regional/Murder-for-Two-4412233','kind':'theater','town':'Mission Valley','lat':32.768,'lng':-117.161},
       {'name':'Casa del Prado Theatre','url':'https://www.broadwayworld.com/san-diego/regional/HOLES-4402020','kind':'theater','town':'Balboa Park','lat':32.7341,'lng':-117.1446},
       {'name':'Lawrence Family JCC','url':'https://www.broadwayworld.com/san-diego/regional/The-Prom-La-Jolla','kind':'community center','town':'La Jolla','lat':32.8328,'lng':-117.2713},
       {'name':'Poway Center for the Performing Arts','url':'https://www.broadwayworld.com/san-diego/regional/Curious-George-and-the-Golden-Meatball-4400196','kind':'performing arts center','town':'Escondido','lat':33.1192,'lng':-117.0864},
       {'name':'Coronado Public Library','url':'https://www.broadwayworld.com/san-diego/regional/Henry-VIPart-3--Part-One-','kind':'library','town':'Downtown','lat':32.7157,'lng':-117.1611}]}
new['oc'].append(mk('Witte Lecture Hall','2027-01-12','Tune Up for the Beethoven Revolution Festival',t='7:00 PM',c='music',desc='Pacific Symphony preview talk with Alan Chapman ahead of the Beethoven Revolution Festival.',u='https://www.pacificsymphony.org/show-details/a-beethoven-celebration-with-alan-chapman',s='Pacific Symphony'))
S=new['sd']
S.append(mk('Jacobs Music Center','2027-01-16','Russian Elegance, American Lyricism: Rachmaninoff and Rorem',end='2027-01-17',t='7:30 PM',c='music',p='$43-$129',desc='San Diego Symphony with conductor Delyana Lazarova in Glinka, Rorem and Rachmaninoff Symphony No. 2.',u='https://www.kpbs.org/events/ongoing/russian-elegance-american-lyricism-rachmaninoff-and-rorem',s='KPBS'))
S.append(mk('North Coast Repertory Theatre','2027-01-06','Vineland Place',end='2027-01-31',t='See listing',c='film',desc='Play running at North Coast Repertory Theatre in Solana Beach.',u='https://northcoastrep.org/season/2026-2027-season/',s='North Coast Repertory Theatre'))
S.append(mk('Scripps Ranch Theatre','2027-01-21','Murder for Two',end='2027-02-13',t='See listing',c='film',desc='Two-actor musical comedy murder mystery at Scripps Ranch Theatre.',u='https://www.broadwayworld.com/san-diego/regional/Murder-for-Two-4412233',s=BWW))
S.append(mk('Casa del Prado Theatre','2027-01-08','HOLES',end='2027-01-17',t='See listing',c='film',desc='Stage version of the novel Holes in Balboa Park.',u='https://www.broadwayworld.com/san-diego/regional/HOLES-4402020',s=BWW))
S.append(mk('Lawrence Family JCC','2027-01-15','The Prom',t='See listing',c='film',desc='JCompany Youth Theatre production of the musical The Prom.',u='https://www.broadwayworld.com/san-diego/regional/The-Prom-La-Jolla',s=BWW))
S.append(mk('Poway Center for the Performing Arts','2027-01-16','Curious George and the Golden Meatball',t='See listing',c='family',desc='Family musical starring Curious George.',u='https://www.broadwayworld.com/san-diego/regional/Curious-George-and-the-Golden-Meatball-4400196',s=BWW))
S.append(mk('Coronado Public Library','2027-01-19','Henry VI, Part 3 (Part One)',t='See listing',c='film',desc='Shakespeare history play staged at the Coronado Public Library.',u='https://www.broadwayworld.com/san-diego/regional/Henry-VIPart-3--Part-One-',s=BWW))
cc='California Center for the Arts, Escondido'
S.append(mk(cc,'2027-01-20','Wild Kratts LIVE! 2.0',t='See listing',c='family',desc='Live stage show based on the Wild Kratts kids series.',u='https://www.broadwayworld.com/san-diego/regional/Wild-Kratts-LIVE2-0',s=BWW))
S.append(mk(cc,'2027-01-09','Bohemian Queen: The Ultimate Queen Tribute',t='See listing',c='music',desc='Queen tribute concert.',u='https://www.broadwayworld.com/san-diego/regional/Bohemian-Queen-The-Ultimate-Queen-Tribute',s=BWW))
S.append(mk(cc,'2027-01-15','Ryan Hamilton: Making Good Time',t='See listing',c='comedy',desc='Stand-up set from comedian Ryan Hamilton.',u='https://www.broadwayworld.com/san-diego/regional/Ryan-HamiltonMaking-Good-Time',s=BWW))
S.append(mk(cc,'2027-01-17','Intimate Classics: Julian Gargiulo',t='See listing',c='music',desc='Classical piano program with Julian Gargiulo.',u='https://www.broadwayworld.com/san-diego/regional/Intimate-ClassicsJulian-Gargiulo',s=BWW))

lim={'oc':400,'sd':450}
for key in ['oc','sd']:
    d=json.load(open(f"{key}_old.json"))
    oldn=len(d['events'])
    names={v['name'] for v in d['venues']}
    for v in newv[key]:
        if v['name'] not in names: d['venues'].append(v); names.add(v['name'])
    vm={v['name']:v for v in d['venues']}
    for e in new[key]:
        v=vm[e['v']]; e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
    ev=d['events']+new[key]
    seen={}; out=[]
    for e in ev:
        last=e.get('end',e['d'])
        if last<TODAY or e['d']>MAXD: continue
        k=(e['v'].lower(),e['d'],slug(e['n']))
        if k in seen: continue
        seen[k]=1
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None, e
        for f in ('n','desc','p','t'):
            if f in e: e[f]=e[f].replace('\u2014',', ').replace('--',', ')
        out.append(e)
    out.sort(key=lambda e:(e['d'],e['n']))
    if len(out)>lim[key]:
        win=[e for e in out if e['d']<=TO]; far=[e for e in out if e['d']>TO]
        out=win+far[:lim[key]-len(win)]
    d.update(updatedAt=now,window={'from':TODAY,'to':TO},events=out)
    json.dump(d,open(f'{key}_new.json','w'),ensure_ascii=False)
    import collections
    print(key,oldn,'->',len(out),collections.Counter(e['c'] for e in out),'venues',len(d['venues']))
    assert len(out)>=oldn/2
