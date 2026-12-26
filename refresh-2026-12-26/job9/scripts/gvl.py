import sys; sys.path.insert(0,'.')
from build import run
PC='https://www.peacecenter.org/events/all'; AA='https://americanarenas.com/venue/peace-concert-hall-at-the-peace-center-sc/'
VG='https://www.visitgreenvillesc.com/events/'
def P(d,n,c,t='See listing',end=None,u=PC,s='Peace Center',desc=None):
    e={'d':d,'t':t,'n':n,'v':'Peace Center','c':c,'u':u,'s':s}
    if end: e['end']=end
    if desc: e['desc']=desc
    return e
new=[
P('2027-01-28','Kurt Elling with Joey Calderazzo','music',desc='Jazz vocalist Kurt Elling performs with pianist Joey Calderazzo.'),
P('2027-01-30',"Greenville Symphony Orchestra: Holst's The Planets",'music','2:00 PM',u=AA,s='American Arenas'),
P('2027-01-30',"Greenville Symphony Orchestra: Holst's The Planets (evening)",'music','7:00 PM',u=AA,s='American Arenas'),
P('2027-01-30','Darin & Brooke Aldridge','music'),
P('2027-01-30','C.S. Lewis On Stage: Further Up & Further In','film',end='2027-01-31'),
P('2027-02-06','Greenville Symphony Orchestra: Tchivzhel Conducts Mendelssohn and Tchaikovsky','music','7:30 PM',u=AA,s='American Arenas'),
P('2027-02-07','Greenville Symphony Orchestra: Tchivzhel Conducts Mendelssohn and Tchaikovsky','music','3:00 PM',u=AA,s='American Arenas'),
P('2027-02-11','Tom Rush','music'),
P('2027-02-12','The Wood Brothers with Chance Emerson','music'),
P('2027-02-13','Twilight in Concert','music','8:00 PM',u=AA,s='American Arenas'),
P('2027-02-15','An Intimate Evening with Gregory Alan Isakov','music','8:00 PM'),
P('2027-02-17','The Last Revel','music'),
P('2027-02-19','Song Sessions: Maia Sharp with Shelly Fairchild and Gary Nichols','music',end='2027-02-20'),
P('2027-02-20','Carmen in Concert','music',end='2027-02-21'),
P('2027-02-23',"Midori & Festival Strings Lucerne Perform Tchaikovsky's Violin Concerto",'music','7:30 PM',u=AA,s='American Arenas'),
P('2027-02-25','Angelique Kidjo','music','7:30 PM',u=AA,s='American Arenas'),
P('2027-02-25','Bronwyn','music'),
P('2027-02-26','Randall Bramblett Band','music'),
P('2027-03-05','Sons of Town Hall','music'),
P('2027-03-06','Lake Street Dive','music','7:30 PM',u=AA,s='American Arenas'),
P('2027-03-09','Festival of Music with Ida Kavafian','music','7:30 PM',u=AA,s='American Arenas'),
P('2027-03-11','Martin Sexton Live Wide Open Tour','music',end='2027-03-12'),
P('2027-03-13','Bartok Concerto for Orchestra','music','7:30 PM',u=AA,s='American Arenas'),
P('2027-03-14','Bartok Concerto for Orchestra','music','3:00 PM',u=AA,s='American Arenas'),
P('2027-03-16','Pilobolus: Trips','film','7:30 PM',u=AA,s='American Arenas',desc='Touring modern dance company Pilobolus brings its show Trips to the Peace Center.'),
P('2027-03-16','Suzanne Vega','music'),
P('2027-03-19','Herb Alpert & The Tijuana Brass','music','8:00 PM',u=AA,s='American Arenas'),
P('2027-03-19','Song Sessions: Maia Sharp with John Paul White & Mary Bragg','music',end='2027-03-20'),
P('2027-03-20','Gary Owen: No Hard Feelings Tour','comedy','8:00 PM',u=AA,s='American Arenas'),
P('2027-03-20','Rhythm Rising: A Percussion Celebration','music',end='2027-03-21'),
P('2027-03-22','Kenny Wayne Shepherd','music'),
{'d':'2027-05-07','end':'2027-05-09','t':'See listing','n':'Artisphere 2027','v':'Downtown Greenville','c':'crafts','u':VG,'s':'VisitGreenvilleSC','desc':'Annual downtown arts festival with juried artists, performances and family activities.'},
{'d':'2027-06-04','end':'2027-06-05','t':'See listing','n':'Greenville Jazz Fest 2027','v':'Downtown Greenville','c':'music','u':VG,'s':'VisitGreenvilleSC'},
{'d':'2027-04-03','t':'See listing','n':'iMAGINE Upstate STEAM Festival 2027','v':'Downtown Greenville','c':'family','u':VG,'s':'VisitGreenvilleSC','desc':'Free hands-on science, tech and art festival on Main Street.'},
{'d':'2027-02-20','t':'See listing','n':'Lunar New Year Greenville Festival 2027','v':'Sum Bar Restaurant and Bar','c':'family','u':VG,'s':'VisitGreenvilleSC'},
]
run('gvl_old.json',new,'Greenville, SC',449,'gvl_new.json',[])
