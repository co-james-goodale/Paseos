import json, re, datetime
TODAY='2026-12-28'; TO='2027-01-27'; MAX='2027-12-28'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(*p): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-','-'.join(p).lower())).strip('-')
def key(e): return (e['v'].lower(), e['d'], re.sub(r'[^a-z0-9]','',e['n'].lower()))
def build(src, out, adds, newvenues, area, cap):
    d=json.load(open(src)); before=len(d['events'])
    vmap={v['name']:v for v in d['venues']}
    for nv in newvenues:
        if nv['name'] not in vmap: d['venues'].append(nv); vmap[nv['name']]=nv
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY and e['d']<=MAX]
    keys={key(e) for e in ev}
    added=0
    for a in adds:
        v=vmap[a['v']]
        e=dict(a); e['id']=slug(a['v'],a['d'],a['n']); e['town']=v['town']; e['lat']=v['lat']; e['lng']=v['lng']
        for k in list(e):
            if e[k] is None: del e[k]
        if key(e) in keys: continue
        keys.add(key(e)); ev.append(e); added+=1
    ids=set(); 
    for e in ev:
        assert e.get('town') and 'lat' in e and 'lng' in e, e
        assert '\u2014' not in json.dumps(e,ensure_ascii=False) and '--' not in (e.get('desc','')+e['n'])
        while e['id'] in ids: e['id']+='-2'
        ids.add(e['id'])
    ev.sort(key=lambda e:(e['d'],e.get('t',''),e['n']))
    ev=ev[:cap]
    d.update(updatedAt=now, window={'from':TODAY,'to':TO}, area=area, events=ev)
    assert len(ev)>=before/2
    json.dump(d,open(out,'w'),ensure_ascii=False)
    print(out, before,'->',len(ev),'added',added)
TG='https://theater.guide/venue/alabama-theatre-birmingham/'
AE='https://allevents.in/birmingham-al/theatre'
b_adds=[
 dict(d='2027-02-05',t='8:00 PM',n='Fink',v='WorkPlay',c='music',u=AE,s='AllEvents'),
 dict(d='2027-02-13',t='8:00 PM',n='Spafford',v='WorkPlay',c='music',u=AE,s='AllEvents'),
]
VT='https://visittuscaloosa.com/events/'
PT='https://patch.com/alabama/tuscaloosa/calendar'
AT='https://allevents.in/tuscaloosa'
t_new=[
 dict(name='Weaver Bolden Branch Library',url='https://www.tuscaloosa-library.org/',kind='library',town='Tuscaloosa',lat=33.2098,lng=-87.5692),
 dict(name='Tuscaloosa Public Library',url='https://www.tuscaloosa-library.org/',kind='library',town='Tuscaloosa',lat=33.2098,lng=-87.5692),
 dict(name='Ernest & Hadley Booksellers',url='https://www.ernestandhadley.com/',kind='shop',town='Tuscaloosa',lat=33.2098,lng=-87.5692),
]
t_adds=[
 dict(d='2027-01-14',t='See listing',n='Kentuck Open Studio: Clay',v='Kentuck Art Center',c='crafts',u=VT,s='Visit Tuscaloosa'),
 dict(d='2027-01-30',t='See listing',n='Tuscaloosa Farmers Market',v='Tuscaloosa River Market',c='markets',u=VT,s='Visit Tuscaloosa'),
 dict(d='2027-03-05',t='See listing',n='First Friday',v='Downtown Tuscaloosa',c='crafts',u=VT,s='Visit Tuscaloosa'),
 dict(d='2027-03-29',t='7:00 PM',n='World on a String: Swinging Songs of Broadway',v='Bama Theatre',c='music',u=PT,s='Patch'),
 dict(d='2026-12-29',t='10:00 AM',n='Storytime Stars',v='Weaver Bolden Branch Library',c='family',u=PT,s='Patch'),
 dict(d='2026-12-29',t='11:00 AM',n='Community Knit and Crochet Group',v='Tuscaloosa Public Library',c='crafts',u=PT,s='Patch'),
 dict(d='2026-12-29',t='2:30 PM',n='Sewing Lab',v='Weaver Bolden Branch Library',c='crafts',u=PT,s='Patch'),
 dict(d='2027-01-09',t='10:00 AM',n="Bumby's Corner Children's Story Hour",v='Ernest & Hadley Booksellers',c='family',u=AT,s='AllEvents'),
 dict(d='2027-01-12',t='See listing',n='Alabama Men\'s Basketball vs. Ole Miss',v='Coleman Coliseum',c='sports',sp='basketball',u=AT,s='AllEvents') if False else None,
]
t_adds=[a for a in t_adds if a]
build('bham.json','bham_out.json',b_adds,[],'Birmingham, AL',449)
build('tusc.json','tusc_out.json',t_adds,t_new,'Tuscaloosa, AL',399)
