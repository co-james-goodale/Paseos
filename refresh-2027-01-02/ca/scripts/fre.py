import sys; sys.path.insert(0,'/home/claude/paseos/refresh-2027-01-02/ca/scripts')
from merge import *
TG='https://theater.guide/venue/save-mart-center/'; CF='https://concertfix.com/concerts/fresno-ca'; AE='https://allevents.in/fresno/comedy'; AA='https://americanarenas.com/venue/saroyan-theatre-at-fresno-convention-center/'
nv=[{'name':'Tower Theatre Lounge','url':'https://concertfix.com/concerts/fresno-ca','kind':'music','town':'Tower District','lat':36.7570,'lng':-119.7990},
    {'name':'Historic Crest Theatre Fresno','url':'https://allevents.in/fresno/comedy','kind':'film','town':'Fresno','lat':36.7378,'lng':-119.7871}]
DOI={'desc':'Disney characters skate through favorite stories in a family ice show.'}
new=[(d,t,'Disney On Ice: Jump In!','Save Mart Center','family',p,TG,'Theater Guide',DOI) for d,t,p in
 [('2027-01-28','7:00 PM','From $43'),('2027-01-29','7:00 PM','From $42'),('2027-01-30','11:00 AM','From $35'),('2027-01-30','3:00 PM','From $33'),('2027-01-30','7:00 PM','From $42'),('2027-01-31','12:00 PM','From $36'),('2027-01-31','4:00 PM','From $42')]]
new+=[
('2027-01-30','2:00 PM','Be Like Blippi','Saroyan Theatre','family','From $77',AA,'American Arenas'),
('2027-01-02','8:00 PM','K-Pop Night',"Strummer's",'music','starting from $27.00',CF,'ConcertFix'),
('2027-01-05','7:00 PM','Just The Tips Tuesday Comedy Show with Eric Lopez','The Lincoln Pub & Grub','comedy','USD 13 to 34',AE,'AllEvents'),
('2027-01-08','6:15 PM','Candlelight: Coldplay & Imagine Dragons Tribute','The Grand 1401','music','starting from $96.00',CF,'ConcertFix'),
('2027-01-08','8:30 PM','Candlelight: Tribute to Juan Gabriel on Strings','The Grand 1401','music','starting from $98.00',CF,'ConcertFix'),
('2027-01-08','7:00 PM','L.A. Guns','Tower Theatre','music',None,CF,'ConcertFix'),
('2027-01-09','7:00 PM','Ari Matti','Tower Theatre','comedy','starting from $82.00',CF,'ConcertFix'),
('2027-01-09','10:00 PM','Ari Matti','Tower Theatre','comedy','starting from $82.00',CF,'ConcertFix'),
('2027-01-09','8:00 PM','Dead Boys',"Strummer's",'music','starting from $56.00',CF,'ConcertFix'),
('2027-01-09','9:00 PM','House Party: A Love Letter to the 2010s',"Strummer's",'music','starting from $43.00',CF,'ConcertFix'),
('2027-01-14','8:00 PM','Tommy Castro And The Painkillers','Tower Theatre Lounge','music','starting from $58.00',CF,'ConcertFix'),
('2027-01-15','6:15 PM','Candlelight: Tribute to Adele','The Grand 1401','music','starting from $98.00',CF,'ConcertFix'),
('2027-01-15','9:00 PM','The Nu Metal Party',"Strummer's",'music','starting from $34.00',CF,'ConcertFix'),
('2027-01-16','9:00 PM','MySpace Nite',"Strummer's",'music','starting from $34.00',CF,'ConcertFix'),
('2027-01-16','7:00 PM','Chingo Bling Live','Club Encore','music','USD 29 to 589',AE,'AllEvents'),
('2027-01-21','8:00 PM','The Shane Dwight Band',"Frank's Place",'music',None,AE,'AllEvents'),
('2027-01-22','7:00 PM','The Dinner Detective Murder Mystery Dinner Show','The Old Spaghetti Factory','film',None,AE,'AllEvents'),
('2027-01-22','8:00 PM',"Wayne's World 35th Anniversary Screening",'Historic Crest Theatre Fresno','film','USD 4 to 7',AE,'AllEvents'),
('2027-01-22','See listing','Regulo Caro','Rainbow Ballroom','music',None,AE,'AllEvents'),
('2027-01-23','7:00 PM','Scary Kids Scaring Kids',"Strummer's",'music','starting from $53.00',CF,'ConcertFix'),
('2027-01-26','8:00 PM','Merkules',"Strummer's",'music','starting from $49.00',CF,'ConcertFix'),
('2027-01-29','7:00 PM','MicroMania Midget Wrestling','Club Encore','sports','USD 29 to 429',AE,'AllEvents',{'sp':'other'}),
('2027-01-29','8:00 PM','Austin Powers 30th Anniversary Screening','Historic Crest Theatre Fresno','film','USD 4 to 7',AE,'AllEvents'),
('2027-01-02','10:00 AM','Exquisite Estate Tag Sale','Estate sale, Fresno 93711','estate',None,'https://www.estatesales.net/CA/Fresno/93711/5201496','EstateSales.net',{'end':'2027-01-03'}),
]
run('freb','Fresno, CA',399,new,nv)
