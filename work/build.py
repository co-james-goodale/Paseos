import json,collections,datetime
d=json.load(open('old.json'))
today='2026-12-28'; to='2027-01-27'
ven={v['name']:v for v in d['venues']}
ev=[e for e in d['events'] if (e.get('end') or e['d'])>=today]
print('kept',len(ev),'of',len(d['events']))
if 'Performance Art Museum' not in ven:
    v={'name':'Performance Art Museum','url':'https://timeout.com/los-angeles/news/15-things-to-look-forward-to-in-l-a-in-2027-122226','kind':'museum','town':'Downtown','lat':34.0407,'lng':-118.2468}
    d['venues'].append(v); ven[v['name']]=v
def add(**e):
    v=ven[e['v']]; e.update(town=v['town'],lat=v['lat'],lng=v['lng'])
    key=(e['v'],e['d'],e['n'].lower())
    if any((x['v'],x['d'],x['n'].lower())==key for x in ev): return
    ev.append(e)
add(id='dolby-theatre-2027-01-24-professor-brian-cox-emergence',d='2027-01-24',t='7:30 PM',n='Professor Brian Cox: Emergence',v='Dolby Theatre',c='family',desc='Physicist Brian Cox brings his live science tour to the Dolby Theatre stage.',u='https://www.discoverlosangeles.com/event/2027/01/24/professor-brian-cox-emergence',s='Discover Los Angeles')
add(id='performance-art-museum-2027-01-15-stelarc-suspension',d='2027-01-15',t='See listing',n='Stelarc Suspension Performance',v='Performance Art Museum',c='crafts',desc='Performance artist Stelarc stages a suspension piece at the new Chinatown performance art museum.',u='https://timeout.com/los-angeles/news/15-things-to-look-forward-to-in-l-a-in-2027-122226',s='Time Out Los Angeles')
ev.sort(key=lambda e:(e['d'],e['n']))
assert all(e.get('town') and 'lat' in e and 'lng' in e for e in ev)
assert len(ev)<450
txt=json.dumps(ev)
assert '\u2014' not in txt and '--' not in txt
out=dict(updatedAt=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),window={'from':today,'to':to},area=d['area'],venues=d['venues'],events=ev)
json.dump(out,open('new.json','w'))
print(len(ev),len(d['venues']),collections.Counter(e['c'] for e in ev))
