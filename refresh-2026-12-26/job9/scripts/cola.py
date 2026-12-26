import sys; sys.path.insert(0,'.')
from build import run
TW='https://americanarenas.com/venue/township-auditorium/'; FEB='https://americanarenas.com/city/columbia-events/february/'
MAR='https://americanarenas.com/city/columbia-events/march/'; SEN='https://americanarenas.com/venue/the-senate-at-tin-roof/'
CLA='https://americanarenas.com/venue/colonial-life-arena/'; BW='https://www.broadwayworld.com/south-carolina/regionalshows/koger-center-for-the-arts'
AA='American Arenas'
def E(d,t,n,v,c,u,s=AA,sp=None,end=None,desc=None):
    e={'d':d,'t':t,'n':n,'v':v,'c':c,'u':u,'s':s}
    if sp: e['sp']=sp
    if end: e['end']=end
    if desc: e['desc']=desc
    return e
T='Township Auditorium'; S='The Senate'; H='Harbison Theatre at Midlands Tech'; C='Colonial Life Arena'; F='Founders Park'; K='Koger Center for the Arts'
MB="South Carolina Men's Basketball vs. "; WB="South Carolina Women's Basketball vs. "; BB='South Carolina Baseball vs. '
new=[
E('2027-02-02','7:30 PM','Chicago',T,'music',TW),
E('2027-02-05','7:00 PM','Ali Siddiq',T,'comedy',TW),
E('2027-03-05','8:00 PM','Joe Bonamassa',T,'music',TW),
E('2027-03-06','3:00 PM','Jeff Dunham',T,'comedy',TW),
E('2027-03-07','8:00 PM','The Rock Orchestra By Candlelight',T,'music',TW),
E('2027-03-13','8:00 PM','Needtobreathe & The National Parks',T,'music',TW),
E('2027-04-16','8:00 PM','Stephanie Mills & Jeffrey Osborne',T,'music',TW),
E('2027-04-27','7:30 PM','Earth, Wind & Fire',T,'music',TW),
E('2027-04-29','7:30 PM','Warren Zeiders & Lakeview',T,'music',TW),
E('2027-05-12','7:00 PM','Foreigner',T,'music',TW),
E('2027-02-05','7:30 PM','The Doo Wop Project',H,'music',FEB),
E('2027-02-06','8:00 PM','49 Winchester',S,'music',FEB),
E('2027-02-06','8:30 PM',MB+'Georgia',C,'sports',FEB,sp='basketball'),
E('2027-02-07','8:00 PM','Mersiv',S,'music',FEB),
E('2027-02-11','6:00 PM',WB+'Texas A&M',C,'sports',FEB,sp='basketball'),
E('2027-02-12','8:00 PM','R&B Unplugged: Trey Songz, Mario, Pretty Ricky & Lloyd',C,'music',FEB),
E('2027-02-13','6:00 PM',MB+'Auburn',C,'sports',FEB,sp='basketball'),
E('2027-02-18','7:30 PM','Kameron Marlowe',S,'music',FEB),
E('2027-02-19','8:00 PM','Kameron Marlowe',S,'music',FEB),
E('2027-02-20','See listing',BB+'Towson',F,'sports',FEB,sp='baseball'),
E('2027-02-20','3:30 PM',MB+'Ole Miss',C,'sports',FEB,sp='basketball'),
E('2027-02-20','7:30 PM','John Lakin Choir Praise Fest',H,'music',FEB),
E('2027-02-21','See listing',BB+'Towson',F,'sports',FEB,sp='baseball'),
E('2027-02-21','3:00 PM',WB+'LSU',C,'sports',FEB,sp='basketball'),
E('2027-02-21','8:00 PM','Peter Hook and The Light',S,'music',FEB),
E('2027-02-24','See listing',BB+'Wright State',F,'sports',FEB,sp='baseball'),
E('2027-02-25','7:00 PM',WB+'Auburn',C,'sports',FEB,sp='basketball'),
E('2027-02-27','8:00 PM','Corey Kent',S,'music',SEN),
E('2027-01-29','7:00 PM','Dusty Slay',S,'comedy',SEN),
E('2027-01-29','9:30 PM','Dusty Slay (late show)',S,'comedy',SEN),
E('2027-01-30','8:00 PM','Shadowgrass',S,'music',SEN),
E('2027-03-03','7:30 PM','Harvey Street',S,'music',SEN),
E('2027-03-04','8:00 PM','Conor Oberst',S,'music',SEN),
E('2027-03-05','7:00 PM','Shuler King',S,'comedy',SEN),
E('2027-03-09','8:00 PM','Samantha Fish',S,'music',SEN),
E('2027-01-27','8:00 PM',MB+'Texas',C,'sports',CLA,sp='basketball'),
E('2027-01-31','3:00 PM',WB+'Kentucky',C,'sports',CLA,sp='basketball'),
E('2027-03-02','8:00 PM',MB+'Florida',C,'sports',MAR,sp='basketball'),
E('2027-03-06','3:30 PM','The Peking Acrobats',H,'family',MAR,desc='Touring Chinese acrobatics troupe performs feats of balance, tumbling and juggling.'),
E('2027-03-08','7:30 PM','WWE Raw',C,'sports',MAR,sp='other'),
E('2027-03-12','8:00 PM','Rumours ATL: A Fleetwood Mac Tribute',S,'music',MAR),
E('2027-03-13','8:00 PM','Band of Horses',S,'music',MAR),
E('2027-03-19','See listing',BB+'Vanderbilt',F,'sports',MAR,sp='baseball'),
E('2027-03-20','See listing',BB+'Vanderbilt',F,'sports',MAR,sp='baseball'),
E('2027-03-21','See listing',BB+'Vanderbilt',F,'sports',MAR,sp='baseball'),
E('2027-03-20','10:00 AM',"St. Pat's in Five Points 2027",'Five Points','family',MAR,desc='Annual St. Patrick\'s Day street festival in the Five Points district.'),
E('2027-03-20','8:00 PM',"Scott Bradlee's Postmodern Jukebox",S,'music',MAR),
E('2027-03-26','7:30 PM','Cigarettes @ Sunset',S,'music',MAR),
E('2027-02-23','See listing','Mamma Mia!',K,'film',BW,s='BroadwayWorld',end='2027-02-28'),
E('2027-03-29','See listing','The Wiz',K,'film',BW,s='BroadwayWorld',end='2027-03-31'),
E('2027-04-06','See listing','Jersey Boys',K,'film',BW,s='BroadwayWorld',end='2027-04-08'),
E('2027-04-23','See listing','Hadestown',K,'film',BW,s='BroadwayWorld'),
E('2027-05-18','See listing','Shucked',K,'film',BW,s='BroadwayWorld',end='2027-05-20'),
E('2027-02-05','10:00 AM','Vintage Market Days of Midlands Upstate','South Carolina State Fairgrounds','flea','https://www.fairsandfestivals.net/events/details/2027-vintage-market-days-of-midlands-upstate',s='FairsAndFestivals.net',end='2027-02-07',desc='Three-day vintage and antiques market with curated vendors; kids under 12 free.'),
]
nv=[{'name':'Five Points','url':'https://americanarenas.com/city/columbia-events/march/','kind':'district','town':'Five Points','lat':33.994,'lng':-81.019}]
def fixes(ev):
    for e in ev:
        if e['n']=="South Carolina Men's Basketball vs. South Carolina" and e['d']=='2026-12-29':
            e['n']="South Carolina Men's Basketball vs. South Carolina State"
run('cola_old.json',new,'Columbia, SC',399,'cola_new.json',nv,fixes)
