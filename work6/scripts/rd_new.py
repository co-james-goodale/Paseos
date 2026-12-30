import sys; sys.path.insert(0,'/home/claude/paseos/work6/scripts')
from merge import run
U='https://www.estatesales.net/NC/Raleigh'
ev=[dict(d='2027-01-28',t='6:30 PM',n='Carolina Hurricanes vs. New York Islanders',v='Lenovo Center',c='sports',sp='hockey',u='https://www.dailyfaceoff.com/teams/carolina-hurricanes/schedule/2027-01-25',s='Daily Faceoff')]
run('rd_old.json',ev,[],'rd_new.json')
