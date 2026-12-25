import sys; sys.path.insert(0,'/home/claude/paseos/scripts'); from build import *
AA='https://americanarenas.com/'
CF='https://concertfix.com/concerts/palm-springs-ca+palm-springs-cultural-center'
SK='https://songkick.com/metro-areas/35680-us-palm-springs/2027'
VG='https://www.visitgreaterpalmsprings.com/event/'
def a(d,t,n,v,p,u,c='music'): return dict(d=d,t=t,n=n,v=v,c=c,p=p,u=AA+u,s='American Arenas')
def cf(d,t,n,v,p): return dict(d=d,t=t,n=n,v=v,c='music',p=p,u=CF,s='ConcertFix')
def sk(d,n,v): return dict(d=d,n=n,v=v,c='music',u=SK,s='Songkick')
def vg(d,t,n,v,u,c='music',**k): return dict(d=d,t=t,n=n,v=v,c=c,u=VG+u,s='Visit Greater Palm Springs',**k)
new=[cf('2026-12-26','7:30 PM','Mariachi Divas','Plaza Theatre','starting from $41.00'),
cf('2026-12-31','5:00 PM','Lucie Arnaz','Plaza Theatre','starting from $85.00'),
cf('2026-12-31','8:00 PM','Palm Springs NYE Outdoor Celebration: Liquid Blue','Agua Caliente Casino Palm Springs','starting from $89.00'),
sk('2027-01-01','Totally Tubular Festival 2027','The Show at Agua Caliente'),
a('2027-01-03','3:00 PM','The Magical Music of Motown','Plaza Theatre','From $86','events/the-magical-music-of-motown-palm-springs-historic-plaza-theatre-sunday-january-3-2027-3-00-pm/'),
sk('2027-01-08','Marc Martel and One Vision of Queen','The Show at Agua Caliente'),
sk('2027-01-09','Common Kings','The Show at Agua Caliente'),
vg('2027-01-12','See listing','McCallum Cabaret: Seth Rudetsky with Beth Leavel','McCallum Theatre','mccallum-cabaret/14612/'),
sk('2027-01-15','Victor Trevino Jr.','The Show at Agua Caliente'),
vg('2027-01-16','8:00 PM','The Temptations and The Four Tops','Fantasy Springs Resort Casino','the-temptations-and-the-four-tops/18436/'),
a('2027-01-20','7:30 PM','The Man In Black: Tribute To Johnny Cash','Plaza Theatre','From $56','events/the-man-in-black-tribute-to-johnny-cash-palm-springs-wednesday-january-20-2027-730-pm/'),
sk('2027-01-22','Three Dog Night','The Show at Agua Caliente'),
a('2027-01-22','7:30 PM','Radu Ratoi','Plaza Theatre','From $58','events/radu-ratoi-palm-springs-historic-plaza-theatre-friday-january-22-2027-7-30-pm/'),
sk('2027-01-23','Train','PGA West'),
sk('2027-01-23','Tommy James and The Shondells with Jason Scheff','The Show at Agua Caliente'),
a('2027-01-23','7:30 PM','Direct From Sweden: The Music of ABBA','Plaza Theatre','From $76','events/direct-from-sweden-the-music-of-abba-palm-springs-saturday-january-23-2027-730-pm/'),
sk('2027-01-24','Rosanne Cash and John Leventhal','Plaza Theatre'),
vg('2027-01-24','See listing','The Indigo Girls With Symphony','McCallum Theatre','the-indigo-girls-with-symphony/14586/'),
a('2027-01-26','7:00 PM','One Fine Day','Palm Canyon Theatre','From $61','events/one-fine-day-palm-springs-palm-canyon-theater-tuesday-january-26-2027-7-00-pm/'),
a('2027-01-26','7:30 PM','Juilliard String Quartet','Plaza Theatre','From $49','events/juilliard-string-quartet-palm-springs-tuesday-january-26-2027-730-pm/'),
vg('2027-01-26','7:00 PM','Coachella Valley Lakers vs. Texas Legends','Acrisure Arena','coachella-valley-lakers-vs-texas-legends/18463/',c='sports',sp='basketball'),
vg('2027-01-27','7:00 PM','Coachella Valley Lakers vs. Valley Suns','Acrisure Arena','coachella-valley-lakers-vs-valley-suns/18464/',c='sports',sp='basketball'),
a('2027-01-27','7:30 PM','Little Shop of Horrors 40th Anniversary Screening with Ellen Greene','Plaza Theatre','From $77','events/little-shop-of-horrors-40th-anniversary-screening-palm-springs-wednesday-january-27-2027-730-pm/',c='film'),
a('2027-01-28','7:30 PM','SixtiesMania','Plaza Theatre','','tickets/sixtiesmania/'),
a('2027-01-29','7:30 PM','John Lloyd Young','Plaza Theatre','','tickets/john-lloyd-young/'),
sk('2027-01-29','Jefferson Starship, Atlanta Rhythm Section, Firefall and Pure Prairie League','The Show at Agua Caliente'),
vg('2027-01-29','7:00 PM','Coachella Valley Lakers vs. Memphis Hustle','Acrisure Arena','coachella-valley-lakers-vs-memphis-hustle/18439/',c='sports',sp='basketball'),
cf('2027-01-30','2:00 PM','Tierney Sutton','Palm Springs Cultural Center','starting from $84.00'),
cf('2027-01-30','7:30 PM','Tierney Sutton (evening)','Palm Springs Cultural Center','starting from $84.00'),
a('2027-01-30','3:00 PM',"Stayin' Alive: A Salute To The Music of The Bee Gees",'Plaza Theatre','','tickets/stayin-alive-a-salute-to-the-music-of-the-bee-gees/'),
vg('2027-01-31','3:00 PM','Coachella Valley Lakers vs. Oklahoma City Blue','Acrisure Arena','coachella-valley-lakers-vs-oklahoma-city-blue/18440/',c='sports',sp='basketball'),
vg('2027-01-31','7:00 PM','Kathy Griffin: Can You Handle This Heat? Palm Springs Residency','Plaza Theatre','can-you-handle-this-heat%3f-the-kathy-griffin-palm-springs-residency/14481/',c='comedy'),
dict(d='2026-12-21',end='2027-01-17',t='See listing',n='Harold Matzner Palm Springs Estate Auction Online',v='Estate sale, Palm Springs 92262',c='estate',u='https://www.estatesales.net/CA/Palm-Springs/92262/5194758',s='EstateSales.net',desc='Online estate auction from Kings Auctions; bidding closes January 17.'),
]
nv=[]
run('ps',new,nv)
