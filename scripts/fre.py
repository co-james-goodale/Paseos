import sys; sys.path.insert(0,'/home/claude/paseos/scripts'); from build import *
SK='https://app.songkick.com/'
def s(d,n,v,u): return dict(d=d,n=n,v=v,c='music',u=SK+u,s='Songkick')
def e(d,n,v,p,u): return dict(d=d,n=n,v=v,c='music',p=p,u='https://www.eventworld.com/'+u,s='Eventworld')
new=[s('2027-01-02','K-Pop Night',"Strummer's",'concerts/43575883-kpop-night-at-strummers'),
e('2027-01-08','L.A. Guns','Tower Theatre','Tickets from $54','la-guns-fresno-tickets-01-08-2027/event/603186'),
e('2027-01-09','Dead Boys',"Strummer's",'Tickets from $631','dead-boys-fresno-tickets-01-09-2027/event/484394'),
e('2027-01-09','DJ Pauly D','Rainbow Ballroom','Tickets from $79','dj-pauly-d-fresno-tickets-01-09-2027/event/519123'),
s('2027-01-09','Los Acosta and Los Cadetes de Rigoberto Cantu','Los Arcos Night Club','concerts/43555806-los-acosta-at-los-arcos-night-club'),
s('2027-01-11','Dopethrone','Summer Fox Brewing Company Van Ness','concerts/43517258-dopethrone-at-summer-fox-brewing-company-van-ness'),
e('2027-01-13','Black Flag','Tioga Sequoia Brewery','Tickets from $78','black-flag-fresno-tickets-01-13-2027/event/625251'),
e('2027-01-14','Tommy Castro and The Painkillers','Tower Theatre','Tickets from $48','tommy-castro-and-the-painkillers-fresno-tickets-01-14-2027/event/625645'),
e('2027-01-15','The Untouchables','Fulton 55','Tickets from $54','the-untouchables-fresno-tickets-01-15-2027/event/617749'),
s('2027-01-15','Grupo Aficion','Los Arcos Night Club','concerts/43533031-grupo-aficion-at-los-arcos-night-club'),
e('2027-01-16','Too $hort','Table Mountain Casino','Tickets from $86','too-hort-friant-tickets-01-16-2027/event/621166'),
e('2027-01-22','Grupo Viada, Regulo Caro and Los Inomicos del Norte','Rainbow Ballroom','Tickets from $77','regulo-caro-fresno-tickets-01-22-2027/event/623473'),
e('2027-01-22','Stunna Girl','Los Arcos Night Club','Tickets from $55','stunna-girl-fresno-tickets-01-22-2027/event/639208'),
e('2027-01-23','Scary Kids Scaring Kids',"Strummer's",'Tickets from $42','scary-kids-scaring-kids-fresno-tickets-01-23-2027/event/605997'),
s('2027-01-23','Los Desvelados and Los Pistones de Uriel Valdez','Los Arcos Night Club','concerts/43558752-los-desvelados-at-los-arcos-night-club'),
dict(d='2027-01-23',end='2027-01-24',n='Jurassic Rock 2027',v='Fulton 55',c='music',u=SK+'festivals/46746-jurassic-rock/id/43529986-jurassic-rock-2027',s='Songkick'),
e('2027-01-25','Yamandu Costa','Paul Shaghoian Concert Hall','Tickets from $1,133','yamandu-costa-fresno-tickets-01-25-2027/event/569468'),
e('2027-01-26','Merkules',"Strummer's",'Tickets from $48','merkules-fresno-tickets-01-26-2027/event/576084'),
s('2027-01-28','Sev Lezu','Procreations Brewing Company','concerts/43569905-sev-lezu-at-procreations-brewing-company'),
e('2027-01-29','Forever Grey','Fulton 55','Tickets from $40','forever-grey-fresno-tickets-01-29-2027/event/640875'),
e('2027-01-30','Metalachi','Fulton 55','Tickets from $66','metalachi-fresno-tickets-01-30-2027/event/640971'),
dict(d='2027-01-28',end='2027-01-31',t='See listing',n='Disney On Ice: Jump In!',v='Save Mart Center',c='family',u='https://gvwire.com/2026/10/13/disney-on-ice-bringing-more-than-50-characters-to-fresnos-save-mart-center-in-january/',s='GV Wire',desc='Ice show featuring more than 50 Disney characters, with seven performances over four days.'),
]
nv=[dict(name='Table Mountain Casino',url='https://www.eventworld.com/too-hort-friant-tickets-01-16-2027/event/621166',kind='casino',town='Clovis',lat=36.8252,lng=-119.7029)]
run('fre',new,nv)
