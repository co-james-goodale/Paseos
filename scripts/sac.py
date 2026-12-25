import sys; sys.path.insert(0,'/home/claude/paseos/scripts'); from build import *
EW='https://www.eventworld.com/sacramento-ca/concerts/january'
m=lambda d,n,v,p='':dict(d=d,n=n,v=v,c='music',p=p,u=EW,s='Eventworld')
new=[m('2027-01-01','Lord Huron','Channel 24','Tickets from $137'),
m('2027-01-08','Styx','The Venue at Thunder Valley Casino Resort','Tickets from $91'),
m('2027-01-10','Armed For Apocalypse & Conjurer','Cafe Colonial'),
m('2027-01-10','Swirlies',"Starlet Room at Harlow's",'Tickets from $68'),
m('2027-01-11','Mustard Plug','Goldfield Trading Post Roseville','Tickets from $45'),
m('2027-01-12','Black Flag','Goldfield Trading Post Roseville','Tickets from $46'),
m('2027-01-14','AJ McLean','Ace of Spades','Tickets from $48'),
m('2027-01-15','Pedro Fernández','Hard Rock Live Sacramento','Tickets from $74'),
m('2027-01-16','New Edition','The Venue at Thunder Valley Casino Resort','Tickets from $171'),
m('2027-01-16','Yächtley Crëw','Hard Rock Live Sacramento','Tickets from $43'),
m('2027-01-16','Artifakts & parkbreezy','The Rink Studios','Tickets from $47'),
m('2027-01-20','Jesse Cook','Crest Theatre','Tickets from $50'),
m('2027-01-20','ALLEYCVT','Channel 24','Tickets from $47'),
m('2027-01-22','Scary Kids Scaring Kids','Goldfield Trading Post Roseville','Tickets from $46'),
m('2027-01-22','Flo Rida & Mitchell Tenpenny','The Venue at Thunder Valley Casino Resort','Tickets from $84'),
m('2027-01-22','Teenage Bottlerocket','Old Ironsides','Tickets from $43'),
m('2027-01-23','Alien Ant Farm','Goldfield Trading Post Roseville','Tickets from $51'),
m('2027-01-23','John Waite','The Venue at Thunder Valley Casino Resort','Tickets from $116'),
m('2027-01-23','The Drowns',"Starlet Room at Harlow's",'Tickets from $38'),
m('2027-01-24','Fruition',"Starlet Room at Harlow's",'Tickets from $38'),
m('2027-01-24','Satsang',"Harlow's",'Tickets from $53'),
m('2027-01-24','FLO','Channel 24','Tickets from $54'),
m('2027-01-28','Sam Burton',"Starlet Room at Harlow's",'Tickets from $38'),
m('2027-01-29','Rosanne Cash & John Leventhal','Mondavi Center','Tickets from $77'),
m('2027-01-30','Common Kings & The Green','The Venue at Thunder Valley Casino Resort','Tickets from $72'),
m('2027-01-30','Dru Hill','Hard Rock Live Sacramento','Tickets from $52'),
m('2027-01-31','Madds Buckley',"Starlet Room at Harlow's",'Tickets from $37'),
]
A='https://americanarenas.com/events/'
cl=[('2027-01-08','6:30 PM','Candlelight: The Best of Hans Zimmer','From $72','candlelight-the-best-of-hans-zimmer-sacramento-friday-january-8-2027-630-pm/'),
('2027-01-08','8:45 PM','Candlelight: Tribute to Fleetwood Mac','From $91','candlelight-tribute-to-fleetwood-mac-sacramento-friday-january-8-2027-845-pm/'),
('2027-01-09','6:30 PM',"Candlelight: Vivaldi's Four Seasons",'From $82','candlelight-vivaldis-four-seasons-sacramento-saturday-january-9-2027-630-pm/'),
('2027-01-15','6:30 PM','Candlelight: From Bach to the Beatles','From $64','candlelight-from-bach-to-the-beatles-sacramento-friday-january-15-2027-630-pm/'),
('2027-01-22','6:30 PM','Candlelight: The Best of Joe Hisaishi','From $73','candlelight-the-best-of-joe-hisaishi-sacramento-california-state-railroad-museum-friday-january-22-2027-6-30-pm/'),
('2027-01-22','8:45 PM','Candlelight: Tribute to TOOL','From $95','candlelight-tribute-to-tool-sacramento-california-state-railroad-museum-friday-january-22-2027-8-45-pm/'),
('2027-01-23','6:30 PM','Candlelight: Queen vs. ABBA Tribute','From $96','candlelight-queen-vs-abba-tribute-sacramento-saturday-january-23-2027-630-pm/'),
('2027-01-24','6:30 PM','Candlelight: Coldplay & Imagine Dragons Tribute','From $68','candlelight-coldplay-and-imagine-dragons-tribute-sacramento-sunday-january-24-2027-630-pm/')]
for d,t,n,p,u in cl: new.append(dict(d=d,t=t,n=n,v='California State Railroad Museum',c='music',p=p,u=A+u,s='American Arenas',desc='Candlelight concert held inside the California State Railroad Museum.'))
new.append(dict(d='2027-01-10',t='6:30 AM',n='Sacramento Winter Antique Faire',v='Sleep Train Arena',c='flea',p='Admission $3, under 16 free',u='https://www.fairsandfestivals.net/events/details/2027-sacramento-winter-antique-faire',s='Fairs and Festivals',desc='One-day antique and collectibles faire at the former Sleep Train Arena site.'))
nv=[dict(name='Sleep Train Arena',url='https://www.fairsandfestivals.net/events/details/2027-sacramento-winter-antique-faire',kind='market',town='West Sacramento',lat=38.6491,lng=-121.5180)]
run('sac',new,nv)
