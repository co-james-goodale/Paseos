import sys; sys.path.insert(0,'/home/claude/paseos/work6/scripts')
from merge import run
U='https://allevents.in/wilmington-nc'; S='AllEvents'
def E(d,t,n,v,c,**k): 
    e=dict(d=d,t=t,n=n,v=v,c=c,u=k.pop('u',U),s=k.pop('s',S)); e.update(k); return e
ev=[
E('2027-01-09','10:00 AM','Free TCG and Sports Card Show','Independence Mall','flea',end='2027-01-10',p='Free',desc='Trading card game and sports card vendors set up for a two day show inside the mall.'),
E('2027-01-10','9:00 AM','Port City Collectibles Convention (SpellFest)','Wilmington Moose Lodge 343','flea'),
E('2027-01-09','7:00 PM','Swing Dance Social','Hannah Block Historic USO Community Arts Center','music'),
E('2027-01-21','7:00 PM','Lie Heavy, The Temp Agency and Archaos',"Reggie's 42nd Street Tavern",'music'),
E('2027-01-29','7:00 PM','Salty Swirl 2027 Contra Dance Weekend','Hannah Block Historic USO Community Arts Center','music',end='2027-01-31'),
E('2027-01-09','7:00 PM','Camille Bliss','723 N. 4th Street','music',p='No cover'),
E('2027-01-08','7:00 PM','Friday Jazz with Rich Zimmerman','723 N. 4th Street','music',p='No cover'),
E('2027-01-14','7:00 PM','Songwriter Showcase: Max Agee','723 N. 4th Street','music'),
E('2027-01-16','7:00 PM','UPWA New Years Massacre 2027','John T. Hoggard High School','sports',sp='other',desc='Independent pro wrestling card staged in the Hoggard High School gym.'),
E('2027-01-17','1:00 PM','14th Annual LIB Chili Cook-off',"Bill's Brewing Company",'family'),
E('2027-01-31','1:00 PM','3rd Annual Chili Cook Off',"The Eagle's Dare",'family',p='Free'),
E('2027-01-23','7:30 PM','A Beautiful Noise: The Neil Diamond Musical','Wilson Center','film',u='https://americanarenas.com/city/wilmington-nc-events/shows/january/',s='American Arenas'),
]
run('wm_old.json',ev,[],'wm_new.json')
ev2=[E('2027-01-29','10:00 AM','Wilmington Antique Show and Vintage Market','Elks Lodge No. 532','flea',end='2027-01-31',u='https://www.fairsandfestivals.net/events/details/2027-wilmington-antique-show-and-vintage-market',s='FairsAndFestivals.net'),
E('2027-01-20','8:00 PM','The California Honeydrops','Brooklyn Arts Center','music',u='https://concertfix.com/concerts/wilmington-nc+brooklyn-arts-center',s='ConcertFix'),
E('2027-02-12','8:00 PM','Zoso: The Ultimate Led Zeppelin Experience','Brooklyn Arts Center','music',u='https://concertfix.com/concerts/wilmington-nc+brooklyn-arts-center',s='ConcertFix')]
run('wm_old.json',ev+ev2,[],'wm_new.json')
