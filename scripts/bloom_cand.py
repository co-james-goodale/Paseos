import json
U='https://americanarenas.com/city/nashville-in-events/'
E=[]
for d,t,n,c in [('2027-01-08','8:00 PM','Hairball','music'),('2027-01-23','8:00 PM','Rare Earth','music'),('2027-01-29','8:00 PM','Grits and Glamour','music'),
('2027-02-06','8:00 PM','The Bellamy Brothers','music'),('2027-02-11','7:30 PM','Three Dog Night','music'),('2027-02-12','7:30 PM','The Price Is Right Live Stage Show','family'),
('2027-02-18','7:30 PM','Blackberry Smoke','music'),('2027-02-19','8:00 PM','The Fab Four: The Ultimate Tribute','music'),('2027-03-04','7:30 PM','Jamey Johnson','music'),
('2027-03-05','8:00 PM','Lonestar','music'),('2027-03-07','7:00 PM','Blue Oyster Cult and Uriah Heep','music'),('2027-03-11','7:30 PM','Night Ranger','music'),
('2027-03-12','8:00 PM','Yacht Rock Revue','music'),('2027-03-13','8:00 PM','Clay Aiken','music'),('2027-03-14','7:00 PM','Vandenberg','music'),
('2027-03-18','7:30 PM','Menopause The Musical','film'),('2027-03-20','8:00 PM','Gene Watson','music'),('2027-04-02','8:00 PM','Melissa Etheridge','music'),
('2027-04-03','8:00 PM','Hotel California: A Salute to The Eagles','music'),('2027-04-09','8:00 PM','Chicago','music')]:
    E.append(dict(d=d,t=t,n=n,v='Brown County Music Center',c=c,u=U,s='American Arenas'))
json.dump({'events':E,'venues':[]},open('bloom_cand.json','w'))
