import sys; sys.path.insert(0,'/home/claude/paseos/scripts')
from build2 import run
OW='https://www.orlandoweekly.com/music/the-biggest-concerts-coming-to-orlando-in-2027/'
def E(d,t,n,v,c,u,s='Orlando Weekly',**k):
    e=dict(d=d,t=t,n=n,v=v,c=c,u=u,s=s); e.update(k); return e
L=[('2027-03-12','Public Image Ltd.','The Plaza Live'),('2027-03-13','Terror & Gorilla Biscuits','The Abbey'),
('2027-03-27','Los Tigres Del Norte','Dr. Phillips Center for the Performing Arts'),('2027-04-02','The Fray','House of Blues Orlando'),
('2027-04-10','Alex Warren','Kia Center'),('2027-04-11','Psychedelic Furs','Hard Rock Live Orlando'),('2027-04-21','The Damned','The Beacham'),
('2027-04-27','Phoebe Bridgers','Kia Center'),('2027-05-05','Flyleaf','House of Blues Orlando'),('2027-05-07','Cursive','The Social'),
('2027-06-09','Slayyyter','Addition Financial Arena'),('2027-10-01','Kings of Leon','Kia Center'),('2027-10-02','Hilary Duff','Kia Center')]
new=[E(d,'See listing',n,v,'music',OW) for d,n,v in L]
new.append(E('2027-11-05','See listing','Electric Daisy Carnival Orlando','Tinker Field','music',OW,end='2027-11-07',desc='Multi-day electronic dance music festival.'))
new.append(E('2027-11-13','See listing','Vans Warped Tour','Camping World Stadium','music',OW,end='2027-11-14',desc='Touring punk and alternative music festival.'))
WF='https://www.wftv.com/news/local/orlando-science-center-announces-return-cosmic-concerts-january-2027/XC46T4F6OZFU5G2X52P6JG3I2A/'
for t,n in [('6:30 PM','Cosmic Concerts: Laser Genesis'),('8:00 PM','Cosmic Concerts: Prince'),('9:30 PM','Cosmic Concerts: Pink Floyd Dark Side of the Moon')]:
    new.append(E('2027-01-16',t,n,'Orlando Science Center','music',WF,s='WFTV',desc='Laser light show set to music in the Dome theater.'))
towns={'Orlando','Winter Park','International Drive','Lake Buena Vista','Kissimmee','Celebration','Winter Garden','Sanford','Oviedo'}
run('orl_old.json','orl_new.json','Orlando, FL',new,[],towns)
