from itertools import zip_longest
names = ["kolhi","sachin","dhoni","yuvi"]
ipl_teams = ["rcb","csk","mi","kxip"]   
ipl_runs = [200,250,300,150]
country = ["india","india"]
info =list(zip_longest(names,ipl_teams,ipl_runs,country,fillvalue="#"))
print(info)
