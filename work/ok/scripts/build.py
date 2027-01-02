import json,re,collections,datetime,sys
W='/home/claude/paseos/work/ok/'
TODAY='2027-01-02'; TO='2027-02-01'; MAX='2028-01-02'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def build(old,area,new,out,cap):
    d=json.load(open(W+old))
    vens={v['name']:v for v in d['venues']}
    evs=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY and e['d']<=MAX]
    seen={(e['v'].lower(),e['d'],e['n'].lower()) for e in evs}
    added=0
    for e in new:
        v=vens[e['v']]
        k=(e['v'].lower(),e['d'],e['n'].lower())
        if k in seen: continue
        e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
        e['id']=slug(e['v']+'-'+e['d']+'-'+e['n'])
        evs.append(e); seen.add(k); added+=1
    evs.sort(key=lambda e:(e['d'],e['n']))
    evs=evs[:cap]
    for e in evs:
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None
        for f in ('n','desc','v'):
            if f in e: assert '\u2014' not in e[f] and '--' not in e[f], e
    doc=dict(updatedAt=now,window={'from':TODAY,'to':TO},area=area,venues=d['venues'],events=evs)
    json.dump(doc,open(W+out,'w'),ensure_ascii=False)
    print(out,len(evs),'added',added,collections.Counter(e['c'] for e in evs))
AA='https://americanarenas.com/city/tulsa-events/january/'
LB='https://americanarenas.com/venue/loony-bin-comedy-club-tulsa/'
def c(d,t,n,v,u): return dict(d=d,t=t,n=n,v=v,c='comedy',u=u,s='American Arenas')
L='Loony Bin Comedy Club Tulsa'; B='Bricktown Comedy Club Tulsa'
tul=[c('2027-01-02','6:00 PM','Brent Morin',L,AA),c('2027-01-02','6:00 PM','Tom Cotter',B,AA),
 c('2027-01-07','7:00 PM','Leah Rudick',L,AA),c('2027-01-08','7:00 PM','Che Durena',L,AA),c('2027-01-09','6:00 PM','Che Durena',L,AA),
 c('2027-01-15','7:00 PM','April Macie',L,LB),c('2027-01-16','6:00 PM','April Macie',L,LB),
 c('2027-01-22','7:00 PM','Kyle Kinane',L,LB),c('2027-01-23','6:00 PM','Kyle Kinane',L,LB),c('2027-01-27','6:30 PM','Cliff Cash',L,LB)]
build('tul_old.json','Tulsa, OK',tul,'tul_new.json',399)
build('okc_old.json','Oklahoma City, OK',[],'okc_new.json',449)
