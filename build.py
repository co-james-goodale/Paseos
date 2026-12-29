import json,re,sys,datetime
from collections import Counter
today='2026-12-29'; to='2027-01-28'; maxd='2027-12-29'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def norm(s): return set(re.findall(r'[a-z0-9]+',s.lower()))-{'the','and','vs','at','a','of'}
AA='https://americanarenas.com/venue/alabama-theatre-birmingham/'
new_b=[
 dict(d='2027-03-03',t='7:30 PM',n='Lake Street Dive & Snacktime',v='Alabama Theatre',c='music',p='From $66',u=AA,s='American Arenas'),
 dict(d='2027-03-09',t='7:00 PM',n='Bethel Music',v='Alabama Theatre',c='music',p='From $48',u=AA,s='American Arenas'),
 dict(d='2027-04-15',t='7:30 PM',n='Jeff Arcuri',v='Alabama Theatre',c='comedy',p='From $66',u=AA,s='American Arenas'),
]
new_t=[]
def run(src,out,new,cap,area):
  d=json.load(open(src)); V={v['name']:v for v in d['venues']}
  before=len(d['events'])
  ev=[e for e in d['events'] if (e.get('end') or e['d'])>=today and e['d']<=maxd]
  past=before-len(ev)
  added=[]
  for e in new:
    dup=any(x['v']==e['v'] and x['d']==e['d'] and (norm(x['n'])&norm(e['n'])) for x in ev)
    if dup: continue
    v=V[e['v']]; e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
    e['id']=slug(f"{e['v']}-{e['d']}-{e['n']}")
    ev.append(e); added.append(e['n'])
  seen=set(); out_ev=[]
  for e in sorted(ev,key=lambda e:(e['d'],e['t'])):
    k=(e['v'],e['d'],e['n'].lower())
    if k in seen: continue
    seen.add(k); out_ev.append(e)
  out_ev=out_ev[:cap]
  for e in out_ev:
    assert all(k in e for k in ('town','lat','lng','id','d','n','v','c','u','s','t'))
    for f in ('n','desc','p','t'):
      if f in e: assert '\u2014' not in e[f] and '--' not in e[f]
  ids=Counter(e['id'] for e in out_ev); assert max(ids.values())==1, ids.most_common(3)
  assert len(out_ev)>=before/2 or past>before/2
  doc=dict(updatedAt=now,window={'from':today,'to':to},area=area,venues=d['venues'],events=out_ev)
  json.dump(doc,open(out,'w'),ensure_ascii=False)
  print(area,'before',before,'past dropped',past,'added',added,'final',len(out_ev),Counter(e['c'] for e in out_ev))
run('bham.json','/home/claude/paseos/work/bham_out.json',new_b,449,'Birmingham, AL')
run('tusc.json','/home/claude/paseos/work/tusc_out.json',new_t,399,'Tuscaloosa, AL')
