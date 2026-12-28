import json,re,sys,datetime
W='/home/claude/paseos/work/'
TODAY='2026-12-28'; TO='2027-01-27'; MAX='2027-12-28'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def merge(src,out,newvenues,newevents):
    d=json.load(open(W+src)); before=len(d['events'])
    vn={v['name']:v for v in d['venues']}
    for v in newvenues:
        if v['name'] not in vn: d['venues'].append(v); vn[v['name']]=v; print('new venue',v['name'])
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY and e['d']<=MAX]
    keys={(norm(e['v']),e['d'],norm(e['n'])) for e in ev}; ids={e['id'] for e in ev}
    added=0
    for e in newevents:
        v=vn[e['v']]; e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
        e['id']=slug(e['v']+'-'+e['d']+'-'+e['n'])
        k=(norm(e['v']),e['d'],norm(e['n']))
        if k in keys or e['id'] in ids: print('dup',e['n']); continue
        for f,val in list(e.items()):
            if isinstance(val,str): assert '\u2014' not in val and '--' not in val.replace('://','')
        ev.append(e); keys.add(k); ids.add(e['id']); added+=1
    ev.sort(key=lambda e:(e['d'],e['n']))
    assert len(ev)<450 and len(ev)>=before/2
    d['events']=ev; d['window']={'from':TODAY,'to':TO}
    d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    json.dump(d,open(W+out,'w'),ensure_ascii=False)
    import collections
    print(out,'before',before,'after',len(ev),'added',added,dict(collections.Counter(e['c'] for e in ev)))

ES='estatesales.net'
TBU='https://www.estatesales.net/FL/Tampa/33647'
tbv=[{'name':'George M. Steinbrenner Field','url':'https://www.mlb.com/yankees/spring-training','kind':'stadium','town':'Tampa','lat':27.9803,'lng':-82.5067}]
tbe=[
 dict(d='2027-01-06',t='4:00 PM',n='January 2027 Collectibles Countdown Auction',v='Estate sale, Clearwater 33760',c='estate',desc='Collectibles auction from Blackwell Auctions.',u=TBU,s=ES),
 dict(d='2027-01-07',end='2027-01-09',t='9:00 AM',n='January Discovery Estate Sale',v='Estate sale, Largo 33771',c='estate',desc='Three day estate sale run by Bng Treasure.',u=TBU,s=ES),
 dict(d='2027-01-07',end='2027-01-09',t='9:00 AM',n="Castaway's Phase II Shore Acres Sale",v='Estate sale, St. Petersburg 33703',c='estate',desc='Second phase of a Shore Acres estate sale by Castaway Estate Sales.',u=TBU,s=ES),
 dict(d='2027-01-08',end='2027-01-09',t='9:00 AM',n='Tampa Commercial Sale',v='Estate sale, Tampa 33619',c='estate',desc='Commercial liquidation sale run by The Estate Venue.',u=TBU,s=ES),
 dict(d='2027-02-20',t='1:05 PM',n='New York Yankees vs. Atlanta Braves (Spring Training)',v='George M. Steinbrenner Field',c='sports',sp='baseball',u='https://www.ticketnews.com/2026/11/yankees-vs-braves-tampa-tickets-on-sale-for-spring-training/',s='TicketNews'),
 dict(d='2027-03-12',t='6:35 PM',n='New York Yankees vs. Toronto Blue Jays (Spring Training)',v='George M. Steinbrenner Field',c='sports',sp='baseball',u='https://www.ticketnews.com/2026/11/yankees-vs-blue-jays-tampa-tickets-on-sale-for-spring-training/',s='TicketNews'),
 dict(d='2027-03-26',t='7:00 PM',n='Pete Davidson',v='Tampa Theatre',c='comedy',u='https://www.livenation.com/venue/KovZpZAFAnEA/tampa-theatre-events',s='Live Nation'),
 dict(d='2027-04-09',t='7:00 PM',n='Peter Antoniou: Brain Teaser',v='Tampa Theatre',c='comedy',u='https://www.livenation.com/venue/KovZpZAFAnEA/tampa-theatre-events',s='Live Nation'),
]
GU='https://www.estatesales.net/FL/Gainesville/32605'
gvv=[{'name':'Estate sale, Keystone Heights 32656','url':'https://www.estatesales.net/FL/Keystone-Heights/32656/5193543','kind':'auction','town':'Gainesville','lat':29.6516,'lng':-82.3248},
     {'name':'Estate sale, Ocala 34471','url':'https://www.estatesales.net/FL/Ocala/34471/5199354','kind':'estate sale','town':'Ocala','lat':29.1872,'lng':-82.1401}]
BU='https://floridagators.com/news/2026/9/8/gators-drop-2027-baseball-schedule'
def bb(d,opp,end=None):
    e=dict(d=d,t='See listing',n='Florida Gators Baseball vs. '+opp,v='Condron Family Ballpark',c='sports',sp='baseball',u=BU,s='FloridaGators.com')
    if end: e['end']=end
    return e
gve=[
 dict(d='2027-01-08',end='2027-01-10',t='9:00 AM',n='MASSIVE Vintage Hoard',v='Estate sale, Gainesville 32653',c='estate',desc='Three day vintage estate sale run by London Bridge Estate Sales.',u=GU,s=ES),
 dict(d='2027-01-08',t='7:00 PM',n='First Live Auction of 2027',v='Estate sale, Keystone Heights 32656',c='estate',desc='Live evening auction from On The Block Auctions in Keystone Heights.',u=GU,s=ES),
 dict(d='2026-12-29',end='2027-01-10',t='See listing',n='Santa Missed These',v='Estate sale, Ocala 34471',c='estate',desc='Holiday themed sale from Brass Pineapple Antiques and Estates.',u=TBU,s=ES),
 bb('2027-04-06','Jacksonville'),bb('2027-04-09','Mississippi State','2027-04-11'),bb('2027-04-13','Florida A&M'),
 bb('2027-04-16','Texas','2027-04-18'),bb('2027-04-20','Kansas'),bb('2027-04-27','Florida State'),bb('2027-04-30','Tennessee','2027-05-02'),
]
merge('tb.json','tb_out.json',tbv,tbe)
merge('gv.json','gv_out.json',gvv,gve)
