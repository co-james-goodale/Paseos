import json,re,datetime
TODAY='2026-12-26'; TO='2027-01-25'; MAXD='2027-12-26'
TC={'Downtown':(40.7608,-111.8910),'University':(40.7649,-111.8421),'Sugar House':(40.7230,-111.8590),'Murray':(40.6669,-111.8879),'West Valley City':(40.6916,-112.0011),'Sandy':(40.5649,-111.8389),'South Jordan':(40.5622,-111.9297),'Lehi':(40.3916,-111.8508),'Ogden':(41.2230,-111.9738),'Park City':(40.6461,-111.4980),
'Provo':(40.2338,-111.6585),'Orem':(40.2969,-111.6946),'Springville':(40.1652,-111.6107),'Pleasant Grove':(40.3641,-111.7385),'American Fork':(40.3769,-111.7958),
'St. George':(37.0965,-113.5684),'Washington':(37.1305,-113.5083),'Ivins':(37.1686,-113.6794),'Hurricane':(37.1753,-113.2899),'Springdale':(37.1889,-112.9986)}
KNOWN={'Natural History Museum of Utah':(40.7640,-111.8227),'Dee Events Center':(41.1838,-111.9483)}
CATS={'music','sports','comedy','film','crafts','flea','markets','estate','family'}
SPS={'football','volleyball','soccer','baseball','lacrosse','basketball','pickleball','hockey','other'}
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def clean(s): return s.replace('\u2014',', ').replace('\u2013','-').replace('--','-') if isinstance(s,str) else s
DROP_IDS_FN=lambda e: (e['v']=='The Depot' and e['d']=='2027-01-02' and 'Club 90s' in e['n'])
def run(key,newfiles,area,cap):
    d=json.load(open(key+'.json'))
    venues=d['venues']; vmap={v['name']:v for v in venues}
    old=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY and e['d']<=MAXD and not DROP_IDS_FN(e)]
    dropped=[e['n'] for e in d['events'] if DROP_IDS_FN(e)]
    new=[]
    for f in newfiles: new+=json.load(open(f))
    newv=[]
    events=list(old)
    def dup(e):
        n=norm(e['n'])
        for x in events:
            if x['v']!=e['v']: continue
            s,en=x['d'],x.get('end') or x['d']
            es,ee=e['d'],e.get('end') or e['d']
            if es<=en and s<=ee:
                m=norm(x['n'])
                if n==m or n[:14]==m[:14] or n in m or m in n: return True
        return False
    added=0
    for e in new:
        e={k:clean(v) for k,v in e.items() if v not in (None,'')}
        if e.get('c') not in CATS: continue
        if e['c']!='sports': e.pop('sp',None)
        elif e.get('sp') not in SPS: e['sp']='other'
        if (e.get('end') or e['d'])<TODAY: continue
        if e.get('end') and e['end']<=e['d']: e.pop('end')
        if 'desc' in e and len(e['desc'])>160: e['desc']=e['desc'][:157].rsplit(' ',1)[0]+'.'
        if dup(e): continue
        v=e['v']
        if v in vmap:
            vv=vmap[v]
        else:
            town=e.get('town') if e.get('town') in TC else None
            if not town: continue
            lat,lng=(e.get('lat'),e.get('lng')) if e.get('lat') and e.get('lng') else KNOWN.get(v,TC[town])
            vv={'name':v,'url':e['u'],'kind':'venue','town':town,'lat':round(lat,4),'lng':round(lng,4)}
            venues.append(vv); vmap[v]=vv; newv.append(v)
        e['town'],e['lat'],e['lng']=vv['town'],vv['lat'],vv['lng']
        e['id']=slug(f"{v}-{e['d']}-{e['n']}")[:120]
        keys=['id','d','end','t','n','v','c','sp','p','desc','u','s','town','lat','lng']
        events.append({k:e[k] for k in keys if k in e}); added+=1
    # dedupe ids
    seen=set(); out=[]
    for e in sorted(events,key=lambda e:(e['d'],e['t'],e['n'])):
        k=(e['v'],e['d'],norm(e['n']))
        if k in seen: continue
        seen.add(k); out.append(e)
    out=out[:cap]
    for e in out: assert e.get('town') and e.get('lat') is not None and e.get('lng') is not None
    doc={'updatedAt':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'window':{'from':TODAY,'to':TO},'area':area,'venues':venues,'events':out}
    s=json.dumps(doc,ensure_ascii=False)
    assert '\u2014' not in s and '--' not in s
    json.dump(doc,open('out_'+key+'.json','w'),ensure_ascii=False)
    import collections
    print(area,'old',len(d['events']),'kept',len(old),'added',added,'final',len(out),'dropped',dropped)
    print('  cats',dict(collections.Counter(e['c'] for e in out)))
    print('  newvenues',newv)
run('slc',['new_slc_music.json','new_slc_other.json'],'Salt Lake City, UT',449)
run('provo',['new_provo.json'],'Provo, UT',399)
run('stg',['new_stg.json'],'St. George, UT',449)
