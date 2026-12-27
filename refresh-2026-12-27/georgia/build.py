import json,re,collections,datetime
TODAY='2026-12-27'; TO='2027-01-26'; LIMIT='2027-12-27'
now=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def run(name,new_events,new_venues):
    o=json.load(open(name+'_orig.json')); d=o['data']; before=len(d['events'])
    vmap={v['name']:v for v in d['venues']}
    added_v=[]
    for v in new_venues:
        if v['name'] not in vmap: d['venues'].append(v); vmap[v['name']]=v; added_v.append(v['name'])
    keys={(e['v'],e['d'],e['n'].lower()) for e in d['events']}
    added=0
    for e in new_events:
        v=vmap[e['v']]; e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
        e['id']=slug(e['v']+'-'+e['d']+'-'+e['n'])
        if (e['v'],e['d'],e['n'].lower()) in keys: continue
        keys.add((e['v'],e['d'],e['n'].lower())); d['events'].append(e); added+=1
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY and e['d']<=LIMIT]
    seen=set(); out=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['n'])):
        k=(e['v'],e['d'],e['n'].lower())
        if k in seen: continue
        seen.add(k); out.append(e)
    assert all(('town' in e and 'lat' in e and 'lng' in e) for e in out)
    for e in out:
        for f in ('n','desc','v','p'):
            if f in e and isinstance(e[f],str): e[f]=e[f].replace('\u2014',', ').replace('--',', ')
    out=out[:450]
    assert len(out)>=before/2
    d.update(updatedAt=now,window={'from':TODAY,'to':TO},events=out)
    json.dump(d,open(name+'_new.json','w'),ensure_ascii=False)
    print(name,before,'->',len(out),'added',added,'new venues',added_v,collections.Counter(e['c'] for e in out))
fan='https://fanduel.com/research/2026-27-atlanta-hawks-schedule-results-tv-channel'
ajc='https://www.ajc.com/sports/atlanta-hawks/schedule'
hawks=[('2027-02-01','Washington Wizards','7:00 PM',fan),('2027-02-05','Boston Celtics','7:00 PM',fan),('2027-02-07','Denver Nuggets','3:00 PM',fan),('2027-02-08','Miami Heat','7:00 PM',fan),('2027-02-10','New Orleans Pelicans','7:00 PM',fan),('2027-02-12','Phoenix Suns','7:00 PM',fan),('2027-02-14','Sacramento Kings','See listing',ajc),('2027-02-16','Toronto Raptors','See listing',ajc)]
atl=[dict(d=a,t=t,n='Atlanta Hawks vs '+o,v='State Farm Arena',c='sports',sp='basketball',u=u,s='FanDuel Research' if u==fan else 'AJC') for a,o,t,u in hawks]
sb='https://sportsbrackets.net/2026/11/13/2027-georgia-baseball-schedule/'
bb=[('2027-02-19','Binghamton'),('2027-02-20','Binghamton'),('2027-02-21','Binghamton'),('2027-02-26','Princeton'),('2027-02-27','Princeton'),('2027-02-28','Princeton'),('2027-03-03','Western Carolina'),('2027-03-05','Elon'),('2027-03-06','Elon'),('2027-03-07','Elon'),('2027-03-10','Georgia State'),('2027-03-12','Fresno State'),('2027-03-13','Fresno State'),('2027-03-14','Fresno State'),('2027-03-23','Kennesaw State'),('2027-03-25','Mississippi State'),('2027-03-26','Mississippi State'),('2027-03-27','Mississippi State'),('2027-03-30','West Georgia')]
ath=[dict(d=a,t='See listing',n='Georgia Bulldogs baseball vs '+o,v='Foley Field',c='sports',sp='baseball',u=sb,s='Sports Brackets') for a,o in bb]
run('atl',atl,[])
run('ath',ath,[dict(name='Foley Field',url='https://georgiadogs.com',kind='stadium',town='Athens',lat=33.9437,lng=-83.3730)])
