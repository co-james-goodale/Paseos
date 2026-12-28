import json,re,sys,datetime,collections
sys.path.insert(0,'.')
from cands import H,M,B,NEWV
TODAY="2026-12-27"; TO="2027-01-26"
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower().replace('&','and'))).strip('-')
def toks(s): return set(re.findall(r'[a-z0-9]+',s.lower()))-{'the','vs','of','and','a','at','in','s','show','late','evening'}
report={}
for key,cands,area in [('hsv',H,'Huntsville, AL'),('mgm',M,'Montgomery, AL'),('mob',B,'Mobile, AL')]:
    d=json.load(open(f'../{key}_old.json'))
    old=len(d['events'])
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=TODAY]
    past=old-len(ev)
    vmap={v['name']:v for v in d['venues']}
    newv=[]
    added=[]
    for (dd,end,t,n,v,c,sp,p,u,s_) in cands:
        s=s_
        if (end or dd)<TODAY: continue
        if v not in vmap:
            if v in NEWV: vmap[v]=NEWV[v]; d['venues'].append(NEWV[v]); newv.append(v)
            else: raise SystemExit('no venue '+v)
        dup=None
        for e in ev:
            if e['d']==dd and (e['v']==v or toks(e['v'])&toks(v)):
                a,b=toks(e['n']),toks(n)
                if a and b and len(a&b)/min(len(a),len(b))>=0.5:
                    # allow distinct showtimes
                    if e['t']==t or t=='See listing' or e['t']=='See listing' or c not in('comedy','sports') : dup=e;break
        if dup:
            if dup['t']=='See listing' and t!='See listing': dup['t']=t; dup['u']=u; dup['s']=s_; added.append('~time '+dd+' '+n)
            if p and not dup.get('p') and dup['u']==u: dup['p']=p
            continue
        vv=vmap[v]
        o={"id":slug(f"{v}-{dd}-{n}"),"d":dd,"t":t,"n":n,"v":v,"c":c,"u":u,"s":s,"town":vv['town'],"lat":vv['lat'],"lng":vv['lng']}
        if end and end!=dd: o['end']=end
        if sp: o['sp']=sp
        if p: o['p']=p
        if any(x['id']==o['id'] for x in ev): o['id']+='-'+slug(t)
        ev.append(o); added.append(f"{dd} {t} {n}")
    # dedupe id
    seen=set(); out=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['t'],e['n'])):
        k=(e['v'],e['d'],e['n'].lower())
        if k in seen: continue
        seen.add(k); out.append(e)
    assert all('town' in e and 'lat' in e and 'lng' in e for e in out)
    for e in out:
        for f in ('n','desc','v'):
            if f in e and ('\u2014' in e[f] or '--' in e[f]): e[f]=e[f].replace('\u2014',', ').replace('--',', ')
    doc={"updatedAt":datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),"window":{"from":TODAY,"to":TO},"area":area,"venues":d['venues'],"events":out}
    json.dump(doc,open(f'{key}_new.json','w'),ensure_ascii=False,separators=(',',':'))
    newv=[x for x in newv if any(e['v']==x for e in out)]; d['venues'][:]=[v for v in d['venues'] if v['name'] not in NEWV or any(e['v']==v['name'] for e in out)]; doc['venues']=d['venues']; json.dump(doc,open(f'{key}_new.json','w'),ensure_ascii=False,separators=(',',':'))
    print(key,'old',old,'past',past,'added',len(added),'final',len(out),'newv',newv)
    for a in added: print('  +',a)
    print(' ',dict(collections.Counter(e['c'] for e in out)))
