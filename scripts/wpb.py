import sys; sys.path.insert(0,'/home/claude/paseos/scripts')
from build2 import run
AA='https://americanarenas.com/city/west-palm-beach-fl-events/shows/february/'
PG='https://americanarenas.com/city/palm-beach-gardens-events/february/'
def E(d,t,n,v,c,u,s='American Arenas',**k):
    e=dict(d=d,t=t,n=n,v=v,c=c,u=u,s=s); e.update(k); return e
K='Kravis Center'; F='First Presbyterian Church of West Palm Beach'; EI='Eissey Campus Theatre'; SO='SoFi Center'
new=[
E('2027-01-27','8:00 AM','WEF Week 3: CSI4*, CSI2*','Wellington International','sports','https://wellingtoninternational.com/events/wef-week-3/','Wellington International',sp='other',end='2027-01-31',desc='Show jumping week of the Winter Equestrian Festival.'),
E('2027-01-09','9:45 AM','Singer Island Beach Polo','Singer Island Beach Polo','sports','https://www.thepalmbeaches.com/blog/events-roundup-what-to-do-this-january-in-the-palm-beaches','Discover the Palm Beaches',sp='other',desc='Polo matches played on the beach on Singer Island in Riviera Beach.'),
E('2027-02-13','8:30 PM','The Bronx Wanderers','The Studio at Mizner Park','music','https://www.livenation.com/event/vvG1VZ_65yEEKv/the-bronx-wanderers-2027','Live Nation'),
E('2027-02-03','6:30 PM','Classical Concert Lectures',K,'music',AA),
E('2027-02-07','3:00 PM','USPA National Polo: Ylvisaker Cup','National Polo Center','sports',AA,sp='other'),
E('2027-02-11','11:00 AM',"Neil Berg's 50 Years of Rock & Roll",K,'music',AA),
E('2027-02-11','6:30 PM','The Musicians of Bremen Live!',K,'family',AA,desc='Family stage show in Persson Hall.'),
E('2027-02-13','10:00 AM','The Musicians of Bremen Live!',K,'family',AA,desc='Family stage show in Persson Hall.'),
E('2027-02-13','2:00 PM','Alvin Ailey American Dance Theater',K,'film',AA,desc='The modern dance company performs in Dreyfoos Concert Hall.'),
E('2027-02-14','3:00 PM',"USPA National Polo: US Open Women's Polo Championship Final",'National Polo Center','sports',AA,sp='other'),
E('2027-02-20','6:15 PM','Candlelight: Coldplay & Imagine Dragons Tribute',F,'music',AA),
E('2027-02-20','8:30 PM','Candlelight: Tribute to Queen',F,'music',AA),
E('2027-02-26','7:30 PM','The Barber of Seville',K,'film',AA),
E('2027-02-09','9:00 PM','TGL: New York Golf Club vs. Jupiter Links Golf Club',SO,'sports',PG,sp='other'),
E('2027-02-22','8:00 PM','TGL: Motor City Golf Club vs. Los Angeles Golf Club',SO,'sports',PG,sp='other'),
E('2027-02-23','5:00 PM','TGL: Boston Common Golf vs. The Bay Golf Club',SO,'sports',PG,sp='other'),
E('2027-02-23','7:00 PM','TGL: Los Angeles Golf Club vs. Atlanta Drive GC',SO,'sports',PG,sp='other'),
E('2027-02-11','7:00 PM','Satisfaction: The International Rolling Stones Show',EI,'music',PG),
E('2027-02-17','7:30 PM','Elements: Earth, Wind & Fire Tribute',EI,'music',PG),
E('2027-02-18','7:00 PM','7 Bridges: The Ultimate Eagles Experience',EI,'music',PG),
E('2027-02-24','7:30 PM','Palm Beach Gardens Concert Band: Heart & Soul',EI,'music',PG),
E('2027-02-26','7:00 PM','Forever Simon and Garfunkel',EI,'music',PG),
E('2027-02-24','See listing','Cognizant Classic in The Palm Beaches','PGA National Resort','sports',PG,sp='other',end='2027-02-28',desc='PGA Tour golf tournament at PGA National.'),
]
for dd,tt in [('2027-02-16','7:30 PM'),('2027-02-17','2:00 PM'),('2027-02-18','7:30 PM'),('2027-02-19','8:00 PM'),('2027-02-20','2:00 PM')]:
    new.append(E(dd,tt,'The Sound of Music',K,'film',AA,desc='Touring production of the Rodgers and Hammerstein musical.'))
nv=[{'name':'Singer Island Beach Polo','url':'https://www.thepalmbeaches.com','kind':'beach','town':'West Palm Beach','lat':26.7153,'lng':-80.0534}]
towns={'West Palm Beach','Palm Beach','Jupiter','Palm Beach Gardens','Wellington','Lake Worth Beach','Delray Beach','Boca Raton'}
run('wpb_old.json','wpb_new.json','Palm Beach, FL',new,nv,towns)
