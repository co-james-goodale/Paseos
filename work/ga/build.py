import json,re,datetime
exec(open('cands.py').read())
today='2026-12-28'; to='2027-01-27'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower().replace("'",''))).strip('-')
KEEP_ATL={"Zoo Year's Eve","Georgia State vs. Coastal Carolina (Men's Basketball)",'Hot Chocolate Run Atlanta'}
def build(name,old,area,adds,newv,market_ends):
    d=json.load(open(old)); n0=len(d['events'])
    vn={v['name']:v for v in d['venues']}
    for k,(u,kind,t,la,ln) in newv.items():
        if k not in vn:
            v={'name':k,'url':u,'kind':kind,'town':t,'lat':la,'lng':ln}; d['venues'].append(v); vn[k]=v
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=today]
    for e in ev:
        if e['v'] in market_ends and e['c']=='markets':
            e['end']=market_ends[e['v']]
    keys={(e['v'],e['d'],e['n'].lower()) for e in ev}; ids={e['id'] for e in ev}
    added=[]
    for (dd,end,t,n,v,c,sp,p,u,s,desc) in adds:
        if (v,dd,n.lower()) in keys: continue
        vv=vn[v]
        e={'id':slug(f'{v}-{dd}-{n}'),'d':dd,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s,'town':vv['town'],'lat':vv['lat'],'lng':vv['lng']}
        if end: e['end']=end
        if sp: e['sp']=sp
        if p: e['p']=p
        if desc: e['desc']=desc
        if e['id'] in ids: continue
        ev.append(e); ids.add(e['id']); keys.add((v,dd,n.lower())); added.append(e)
    for e in ev:
        assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None, e
        for k in ('n','desc','v'):
            if k in e: assert '\u2014' not in e[k] and '--' not in e[k], e
    ev.sort(key=lambda e:(e['d'],e['t'],e['n']))
    assert len(ev)<450
    out={'updatedAt':now,'window':{'from':today,'to':to},'area':area,'venues':d['venues'],'events':ev}
    json.dump(out,open(f'{name}_new.json','w'),ensure_ascii=False,separators=(',',':'))
    import collections
    print(name,n0,'->',len(ev),'added',len(added),collections.Counter(e['c'] for e in ev), 'past dropped',n0-(len(ev)-len(added)))
atl_adds=[x for x in ATL if x[3] in KEEP_ATL or x[5]=='estate' and x[3]!='HUGE']
build('atl','atl_old.json','Atlanta, GA',atl_adds,NEWV_ATL,
 {'Freedom Farmers Market':'2027-01-23','Marietta Square Farmers Market':'2027-01-23','Oakhurst Farmers Market':'2027-01-23','Grant Park Farmers Market':'2027-01-24','East Point Farmers Market':'2027-01-27'})
build('ath','ath_old.json','Athens, GA',[],{},{})
