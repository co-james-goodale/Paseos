import json,re,datetime,collections
TODAY='2027-01-02'; TO='2027-02-01'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(*p): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-','-'.join(p).lower())).strip('-')
def mk(d,v,n,**k):
    e={'id':slug(v,d,n),'d':d,'n':n,'v':v}; e.update(k); return e
AUS_NEW_VEN=[{'name':'Estate sale (78621)','url':'https://www.estatesales.net/TX/Elgin/78621/5201550','kind':'estate sale','town':'Pflugerville','lat':30.4394,'lng':-97.62}]
AUS=[
 mk('2027-01-02','Estate sale (78621)','$20 Fill Up A Box Sale',end=None,t='8:30 AM',c='estate',desc='One day fill a box sale in Elgin run by Dixie Chatham.',u='https://www.estatesales.net/TX/Elgin/78621/5201550',s='EstateSales.net'),
 mk('2027-01-02','Estate sale (78702)','Treasures',end='2027-01-04',t='12:00 PM',c='estate',desc='East Austin sale by Treasure Island on E 12th St, open noon to 5 PM each day.',u='https://www.estatesales.net/TX/Austin/78702/5202441',s='EstateSales.net'),
 mk('2027-01-23',"Antone's Nightclub",'Jackie Venson',c='music',t='See listing',p='from $43',u='https://www.eventworld.com/austin-tx/concerts/january',s='EventWorld'),
]
SA=[
 mk('2027-01-03','Estate sale (78006)','Luxury Designer Sale',t='2:00 PM',c='estate',desc='Boerne sale of designer handbags and luxury accessories by Authentique Luxury.',u='https://www.estatesales.net/TX/Boerne/78006/5201751',s='EstateSales.net'),
 mk('2027-01-10','Lila Cockrell Theatre','Beethoven Celebration',t='3:30 PM',c='music',p='from $80',u='https://americanarenas.com/city/san-antonio-events/concerts/january/',s='American Arenas'),
 mk('2027-01-16','Paper Tiger','Corbeau Hangs',t='9:00 PM',c='music',p='from $36',desc='Show in the Side Room at Paper Tiger.',u='https://americanarenas.com/city/san-antonio-events/concerts/january/',s='American Arenas'),
]
def run(src,out,new,newven):
    d=json.load(open(src)); before=len(d['events'])
    d['venues']+= [v for v in newven if v['name'] not in {x['name'] for x in d['venues']}]
    vm={v['name']:v for v in d['venues']}
    ev=[e for e in d['events'] if not (e['d']<TODAY and (e.get('end') or '')<TODAY)]
    past=before-len(ev)
    keys={(e['v'],e['d'],e['n'].lower()) for e in ev}; ids={e['id'] for e in ev}
    added=0
    for e in new:
        e={k:v for k,v in e.items() if v is not None}
        vv=vm[e['v']]; e.update(town=vv['town'],lat=vv['lat'],lng=vv['lng'])
        if (e['v'],e['d'],e['n'].lower()) in keys or e['id'] in ids: continue
        ev.append(e); added+=1
    ev.sort(key=lambda e:(e['d'],e.get('t',''),e['n']))
    for e in ev:
        assert all(k in e for k in ('town','lat','lng','id','d','n','v','c','u','s'))
        for k,v in e.items():
            if isinstance(v,str): assert '\u2014' not in v and '--' not in v.replace('://',''), (k,v)
    assert len(ev)<450
    d['events']=ev; d['updatedAt']=now; d['window']={'from':TODAY,'to':TO}
    json.dump(d,open(out,'w'),ensure_ascii=False,separators=(',',':'))
    print(out,'before',before,'past dropped',past,'added',added,'total',len(ev),collections.Counter(e['c'] for e in ev))
run('aus_cur.json','/home/claude/paseos/work/aus_out.json',AUS,AUS_NEW_VEN)
run('sa_cur.json','/home/claude/paseos/work/sa_out.json',SA,[])
