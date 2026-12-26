import json,re,sys,collections
from datetime import datetime,timezone
TODAY='2026-12-26'; TO='2027-01-25'; MAXD='2027-12-26'
W='/home/claude/paseos/refresh-2026-12-26/job9/'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
STOP={'the','a','and','of','vs','in','at','with','concert','tour','an','live','s','sc'}
def toks(n): return {t for t in re.findall(r'[a-z0-9]+',n.lower().replace('&','and')) if t not in STOP}
def dup(a,ev):
    for e in ev:
        if e['v']==a['v'] and e['d']==a['d']:
            ta,tb=toks(a['n']),toks(e['n'])
            if not ta or not tb: continue
            if len(ta&tb)/min(len(ta),len(tb))>=0.5: return True
    return False
def run(old,new,area,cap,out,newvenues,fixes=None):
    d=json.load(open(W+old))
    n0=len(d['events'])
    vmap={v['name']:v for v in d['venues']}
    for nv in newvenues:
        if nv['name'] not in vmap: d['venues'].append(nv); vmap[nv['name']]=nv
    ev=[e for e in d['events'] if max(e['d'],e.get('end',e['d']))>=TODAY and e['d']<=MAXD]
    past=n0-len(ev)
    if fixes: fixes(ev)
    added=collections.Counter(); addn=0
    for a in new:
        v=vmap[a['v']]
        a.setdefault('town',v['town']); a.setdefault('lat',v['lat']); a.setdefault('lng',v['lng'])
        a['id']=slug(f"{a['v']}-{a['d']}-{a['n']}")
        if a['d']<TODAY or dup(a,ev) or any(e['id']==a['id'] for e in ev): continue
        ev.append(a); added[a['c']]+=1; addn+=1
    ids=set(); ev2=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['t'],e['n'])):
        if e['id'] in ids: continue
        ids.add(e['id']); ev2.append(e)
    ev2=ev2[:cap]
    for e in ev2:
        assert all(k in e for k in ('town','lat','lng','id','d','t','n','v','c','u','s'))
        for k in ('n','desc'):
            if k in e: assert '\u2014' not in e[k] and '--' not in e[k], e
    doc={'updatedAt':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'window':{'from':TODAY,'to':TO},'area':area,'venues':d['venues'],'events':ev2}
    json.dump(doc,open(W+out,'w'),ensure_ascii=False)
    print(out,'old',n0,'past dropped',past,'added',addn,dict(added),'total',len(ev2),dict(collections.Counter(e['c'] for e in ev2)))
