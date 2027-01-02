import json,re,datetime,collections
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
FROM,TO='2027-01-02','2027-02-01'
B='/home/claude/paseos/refresh-2027-01-02/ca/'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
STOP={'the','and','with','tour','live','presents','vs','show','tribute','concert','presented','2027','2026','candlelight'}
import unicodedata
def toks(s): return {w for w in re.findall(r'[a-z0-9]+',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()) if len(w)>2 and w not in STOP}
TOWNS={'Downtown':(38.5816,-121.4944),'Folsom':(38.6780,-121.1761),'Elk Grove':(38.4088,-121.3716),'Roseville':(38.7521,-121.2880),
 'Fresno':(36.7378,-119.7871),'Clovis':(36.8252,-119.7029),'Tower District':(36.7570,-119.7990),'Palm Desert':(33.7222,-116.3745)}
def run(f,area,cap,new,newvenues):
    d=json.load(open(B+f+'.json'))
    venues={v['name']:v for v in d['venues']}
    for nv in newvenues:
        if nv['name'] not in venues:
            venues[nv['name']]=nv; d['venues'].append(nv)
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=FROM and e['d']<='2027-12-31']
    past=len(d['events'])-len(ev)
    added=[];skipped_cap=0
    def dup(n):
        for e in ev:
            if e['v']==n['v'] and e['d']==n['d']:
                if e['id']==n['id']: return True
                if n['c']=='sports' and e['c']=='sports': return True
                a,b=toks(e['n']),toks(n['n'])
                if a and b and len(a&b)/min(len(a),len(b))>=0.5:
                    if e.get('t')==n.get('t') or 'See listing' in (e.get('t'),n.get('t')) or e['c'] in('estate','markets','family'): return True
        return False
    for r in new:
        dt,t,n,v,c,p,u,s=r[:8]; extra=r[8] if len(r)>8 else {}
        if extra.get('end',dt)<FROM: continue
        if v not in venues: raise SystemExit('no venue '+v)
        vv=venues[v]
        e={'id':slug(f'{v}-{dt}-{n}' + ('-'+t if t not in('See listing','All day') else '')),'d':dt,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s,'town':vv['town'],'lat':vv['lat'],'lng':vv['lng']}
        if p: e['p']=p
        e.update(extra)
        if dup(e): continue
        if len(ev)>=cap: skipped_cap+=1; continue
        ev.append(e); added.append(e)
    ev.sort(key=lambda e:(e['d'],e.get('t',''),e['n']))
    ids=collections.Counter(e['id'] for e in ev); assert max(ids.values())==1,[k for k,v in ids.items() if v>1]
    for e in ev:
        assert e['town'] and e['lat'] and e['lng']
        for k in ('n','desc','t','p'):
            if k in e: assert '\u2014' not in e[k] and '--' not in e[k], e
    out=dict(d); out.update(updatedAt=now,window={'from':FROM,'to':TO},area=area,venues=d['venues'],events=ev)
    json.dump(out,open(B+f+'_out.json','w'),ensure_ascii=False,separators=(',',':'))
    print(f,'old',len(d['events']),'past dropped',past,'added',len(added),'cap-skipped',skipped_cap,'final',len(ev),collections.Counter(e['c'] for e in ev))
    print('  added by cat',collections.Counter(e['c'] for e in added))
    return added
