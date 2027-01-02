import json
AC='https://americanarenas.com/city/indianapolis-events/concerts/january/'
BJ='https://americanarenas.com/city/indianapolis-events/broadway/january/'
BF='https://americanarenas.com/city/indianapolis-events/broadway/february/'
CF='https://concertfix.com/concerts/indianapolis-in+murat-theatre-at-old-national-centre'
SK='https://songkick.com/venues/2632533-hifi'
E=[]
def a(d,t,n,v,c,u,s): E.append(dict(d=d,t=t,n=n,v=v,c=c,u=u,s=s))
for d,t,n,v in [('2027-01-02','9:00 PM','Connor McLaren','HI-FI'),
 ('2027-01-08','7:30 PM',"ISO: Stravinsky's Petrushka",'Hilbert Circle Theatre'),
 ('2027-01-08','8:00 PM',"Russ Baum Band's Holiday Hangover",'HI-FI'),
 ('2027-01-08','8:00 PM','Radio Flower','Turntable'),
 ('2027-01-09','5:30 PM',"ISO: Stravinsky's Petrushka",'Hilbert Circle Theatre'),
 ('2027-01-09','7:00 PM','Wolftooth','HI-FI'),
 ('2027-01-14','8:00 PM','First Day Back','HI-FI'),
 ('2027-01-15','7:30 PM','Cody Fry','Hilbert Circle Theatre'),
 ('2027-01-15','8:30 PM','Robin Raps x Bloody Knuckles','HI-FI'),
 ('2027-01-15','8:45 PM','Henry Lee Summer','Eight Seconds Saloon'),
 ('2027-01-16','7:30 PM','Cody Fry','Hilbert Circle Theatre'),
 ('2027-01-16','7:30 PM','Indianapolis Chamber Orchestra: Nature and Soul, Schubert and Mahler','Schrott Center for the Arts'),
 ('2027-01-16','7:30 PM','Feverdream','HI-FI'),
 ('2027-01-16','10:00 PM','Ven, Bailalo: Noche Latina','The Vogue'),
 ('2027-01-20','8:00 PM','Trey Hensley','HI-FI'),
 ('2027-01-21','11:00 AM','ISO: Romantic Legacy','Hilbert Circle Theatre'),
 ('2027-01-22','7:30 PM','ISO: Romantic Legacy','Hilbert Circle Theatre'),
 ('2027-01-22','8:00 PM','S.G. Goodman','Turntable'),
 ('2027-01-23','5:30 PM','ISO: Romantic Legacy','Hilbert Circle Theatre'),
 ('2027-01-23','8:00 PM','Braxton Keith','Egyptian Room at Old National Centre')]:
    a(d,t,n,v,'music',AC,'American Arenas')
a('2027-01-08','See listing','Megan Maudlin','HI-FI','music',SK,'Songkick')
som={'2027-01-12':'7:00 PM','2027-01-13':'7:00 PM','2027-01-14':'7:00 PM','2027-01-15':'7:00 PM','2027-01-16':'2:00 PM & 7:30 PM','2027-01-17':'1:00 PM & 6:30 PM'}
for d,t in som.items(): a(d,t,'The Sound of Music','Clowes Memorial Hall','film',BJ,'American Arenas')
pj={'2027-01-26':'7:30 PM','2027-01-27':'6:30 PM','2027-01-30':'5:00 PM','2027-01-31':'2:00 PM'}
for d,t in pj.items(): a(d,t,'Purpose','Indiana Repertory Theatre','film',BJ,'American Arenas')
pf={'2027-02-04':'7:30 PM','2027-02-05':'7:30 PM','2027-02-06':'1:00 PM & 5:00 PM','2027-02-07':'2:00 PM & 6:00 PM','2027-02-09':'6:30 PM','2027-02-10':'7:30 PM','2027-02-11':'7:30 PM','2027-02-12':'7:30 PM','2027-02-13':'4:00 PM & 8:00 PM','2027-02-18':'2:00 PM','2027-02-20':'1:00 PM'}
for d,t in pf.items(): a(d,t,'Purpose','Indiana Repertory Theatre','film',BF,'American Arenas')
for d,t in {'2027-02-16':'7:30 PM','2027-02-17':'6:30 PM','2027-02-18':'7:30 PM','2027-02-19':'7:30 PM','2027-02-20':'5:00 PM'}.items():
    a(d,t,'Little Women','Indiana Repertory Theatre','film',BF,'American Arenas')
a('2027-02-19','7:30 PM','Romeo and Juliet','Clowes Memorial Hall','film',BF,'American Arenas')
for d,t,n,c in [('2027-01-15','7:30 PM','The Elvis Tribute Artist Spectacular','music'),('2027-01-23','7:30 PM','Ms. Pat','comedy'),
 ('2027-01-29','8:00 PM','Sin Bandera','music'),('2027-01-30','11:00 AM','Laurie Berkner','family'),('2027-02-05','7:00 PM','Jeff Dunham','comedy'),
 ('2027-02-06','7:30 PM','The Legend of Korra in Concert','music'),('2027-02-07','7:00 PM','Xscape','music'),('2027-02-15','8:00 PM','Joe Bonamassa','music'),
 ('2027-02-18','7:30 PM','Sonic Live in Concert','music'),('2027-02-26','7:30 PM','Twilight in Concert','music'),('2027-02-27','8:00 PM','Jeff Arcuri','comedy'),
 ('2027-03-04','7:00 PM','Wynonna Judd','music'),('2027-03-07','7:00 PM','Legacy: A Pink Floyd Show by The Harry Waters Band','music'),('2027-03-10','7:30 PM','John Cleese','comedy'),
 ('2027-03-20','7:00 PM',"You've Still Got A Friend",'music'),('2027-03-27','7:00 PM','Skillet, Pop Evil and Heal The Hurt','music'),('2027-04-03','7:00 PM','Air Supply','music'),
 ('2027-04-10','7:30 PM','The Amy Winehouse Band','music'),('2027-04-21','7:00 PM','Dropout Improv','comedy'),('2027-04-22','8:00 PM','Ha*Ash','music'),('2027-04-23','7:00 PM','Ron White','comedy'),
 ('2027-04-24','7:30 PM','Beck','music'),('2027-05-07','7:00 PM',"Josh Johnson's Comedy Band Camp",'comedy'),('2027-05-08','8:30 PM',"Josh Johnson's Comedy Band Camp",'comedy'),
 ('2027-05-15','7:30 PM','Stewart Copeland','music'),('2027-06-05','7:30 PM','Jewel','music'),('2027-06-06','7:00 PM','Sarah Silverman','comedy'),('2027-07-15','8:00 PM','Donny Osmond','music'),
 ('2027-08-07','8:00 PM','Mary Chapin Carpenter and Hiss Golden Messenger','music'),('2027-08-20','8:30 PM','Franco Escamilla','comedy')]:
    a(d,t,n,'Murat Theatre at Old National Centre',c,CF,'ConcertFix')
json.dump({'events':E,'venues':[]},open('indy_cand.json','w'))
print(len(E))
