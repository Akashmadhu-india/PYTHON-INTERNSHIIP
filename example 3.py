class Hero:
    def __init__(self):
        self.name="dboss"
        self.age=47
        self.mob=54321 
        self.movies="55"
    def act(self):
        print("hero is acting")
    def fight(self):
        print("hero is fighting") 
h1=Hero()
print(h1.name) 
print(h1.age)        
print(h1.movies) 
print(h1.mob) 
h1.act()
h1.fight()
h1.noOfHits=25
h1.height=6.2
h1.age=48
h1.mob=665544
h2=h1
h3=h2
print(h3.name)
print(h2.age)
print(h1.mob)
print(h2.movies)
print(h3.noOfHits)
print(h1.height)
h1.act()
h1.fight()