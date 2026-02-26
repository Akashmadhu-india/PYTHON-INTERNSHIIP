class Fan:
    def __init__(self):
        self.brand = "Bajaj"
        self.color = "Black"
        self.cost = 3000
        print(self)       # prints object reference (something like <__main__.Fan object at 0x...>)
        f1 = Fan()          # assigns the CLASS Fan, not an object!
        print(f1)         # prints <class '__main__.Fan'>
        f2 = f1           # assigns the same class to f2
        print(f2)         # prints <class '__main__.Fan'>

        print(id(f1))     # id of the class object (Fan)
        print(id(f2))     # same id, since f2 points to f1
        print(f1 is f2)   # True, because they are the same class
