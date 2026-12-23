import json,collections,datetime,sys
FROM,TO='2026-12-23','2027-01-22'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def build(src,out,adds):
    d=json.load(open(src)); n0=len(d['events'])
    vmap={v['name']:v for v in d['venues']}
    ev=[e for e in d['events'] if (e.get('end') or e['d'])>=FROM]
    for a in adds:
        v=vmap[a['v']]; a.update(town=v['town'],lat=v['lat'],lng=v['lng'])
        ev.append(a)
    seen=set(); res=[]
    for e in sorted(ev,key=lambda e:(e['d'],e['t'],e['n'])):
        k=(e['v'].lower(),e['d'],e['n'].lower())
        if k in seen: continue
        seen.add(k); res.append(e)
    for e in res:
        assert all(k in e for k in ('town','lat','lng','id','d','t','n','v','c','u','s'))
        for k in ('n','desc','v'):
            if k in e: assert '\u2014' not in e[k] and '--' not in e[k], e[k]
    d['events']=res; d['updatedAt']=now; d['window']={'from':FROM,'to':TO}
    json.dump(d,open(out,'w'),ensure_ascii=False)
    print(out,n0,'->',len(res),collections.Counter(e['c'] for e in res))
mac_adds=[
 dict(id='startup-studios-2027-01-09-fatejacket-two-inch-drop-tinywolf-imposter',d='2027-01-09',t='7:00 PM',n='FateJacket, Two Inch Drop, tinyWOLF & IMPOSTER',v='stARTup Studios',c='music',desc='Four-band rock bill at The Crucible inside stARTup Studios, doors at 6 PM.',u='https://allevents.in/macon/fatejacket-two-inch-drop-tinywolf-and-imposter/200031346678146',s='AllEvents'),
 dict(id='grants-lounge-2027-01-22-henry-cruz-band',d='2027-01-22',t='9:00 PM',n='Henry Cruz Band',v="Grant's Lounge",c='music',desc="Live band night at Grant's Lounge on Poplar Street.",u='https://allevents.in/macon/henry-cruz-band-at-grants-lounge/200031346678549',s='AllEvents'),
]
build('macon.json','macon_out.json',mac_adds)
build('col.json','col_out.json',[])
