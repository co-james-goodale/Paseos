import json,re,sys,datetime,collections
W='/home/claude/paseos/work/'
TODAY='2026-12-28'; TO='2027-01-27'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def build(old,new,out,cap):
    d=json.load(open(W+old)); V={v['name']:v for v in d['venues']}
    ev=[e for e in d['events'] if max(e['d'],e.get('end',e['d']))>=TODAY]
    keys={(e['v'],e['d'],slug(e['n'])) for e in ev}
    vd={(e['v'],e['d']) for e in ev}
    added=[]
    for n in new:
        v=V[n['v']]
        k=(n['v'],n['d'],slug(n['n']))
        if k in keys or (n['v'],n['d']) in vd and n.get('strict_vd'): print('skip',k); continue
        n.pop('strict_vd',None)
        e=dict(n); e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
        e['id']=slug(n['v']+' '+n['d']+' '+n['n'])
        ev.append(e); keys.add(k); vd.add((n['v'],n['d'])); added.append(e)
    ev.sort(key=lambda e:(e['d'],e['n']))
    assert len(ev)<cap and len(ev)>=len(d['events'])/2
    for e in ev: assert e.get('town') and 'lat' in e and 'lng' in e
    txt=json.dumps(ev)
    assert '\u2014' not in txt and '--' not in txt
    doc=dict(updatedAt=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),window={'from':TODAY,'to':TO},area=d['area'],venues=d['venues'],events=ev)
    json.dump(doc,open(W+out,'w'))
    print(out,len(d['events']),'->',len(ev),'added',len(added),collections.Counter(e['c'] for e in added),collections.Counter(e['c'] for e in ev))
CC="Cat's Cradle"; CB="Cat's Cradle Back Room"; U='https://catscradle.com/events'; S="Cat's Cradle"
rd=[(CC,'2027-02-06','8:00 PM','27th Annual Bob Marley Bash'),(CB,'2027-02-20','8:00 PM','Amelia Day'),
(CC,'2027-03-02','8:00 PM','Wild Pink'),(CB,'2027-03-05','8:00 PM','Aubory Bugg'),(CB,'2027-03-06','8:00 PM','The Braymores'),
(CB,'2027-03-07','8:00 PM','Mary Gauthier'),(CC,'2027-03-10','8:00 PM','Missio'),(CB,'2027-03-10','8:00 PM','The Criticals'),
(CB,'2027-03-11','8:00 PM','Radio Free Alice'),(CC,'2027-03-11','8:00 PM','Swervedriver'),('Motorco Music Hall','2027-03-15','7:00 PM','Midrift'),
(CC,'2027-03-19','8:00 PM','Gus Dapperton'),('Local 506','2027-03-19','8:00 PM','Worldpeace DMT'),(CC,'2027-03-20','8:00 PM','Hurray For The Riff Raff'),
(CB,'2027-03-22','8:00 PM','Kumo 99'),(CC,'2027-03-23','7:00 PM','Destroy Boys Presents Foie Gras'),(CC,'2027-03-24','7:00 PM','Melrose Avenue'),
(CB,'2027-03-24','8:00 PM','DUG'),(CB,'2027-03-25','8:00 PM','Lime Garden'),(CC,'2027-03-28','8:00 PM','Caroline Rose'),
(CC,'2027-03-29','7:00 PM','Haken'),(CC,'2027-03-31','8:00 PM','Cornelius')]
rdn=[dict(v=a,d=b,t=c,n=n,c='music',u=U,s=S,strict_vd=a in(CC,CB) and False) for a,b,c,n in rd]
# strict check: same venue+date existing with different name -> print for review
TG='https://theater.guide/venue/dead-crow-comedy-room/'
wn=[dict(v='Dead Crow Comedy Room',d=x,t='7:00 PM',n=n,c='comedy',u=TG,s='Theater Guide') for x,n in [('2027-02-06','Olivia Carter'),('2027-02-19','Mary Mack'),('2027-02-20','Mary Mack')]]
if sys.argv[1:]==['check']:
    for old,new in [('rd_old.json',rdn),('wil_old.json',wn)]:
        d=json.load(open(W+old)); vd={(e['v'],e['d']):e['n'] for e in d['events']}
        for n in new:
            if (n['v'],n['d']) in vd: print('CONFLICT',n['v'],n['d'],n['n'],'vs',vd[(n['v'],n['d'])])
else:
    build('rd_old.json',rdn,'rd_new.json',450); build('wil_old.json',wn,'wil_new.json',400)
