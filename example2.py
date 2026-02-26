class Student:
    def __init__(self):
        self.name="rama"
        self.age=21
        self.mob=54321 
        self.qualification="BE"
    def eat(self):
        print("student is eating")
    def study(self):
        print("student is studying") 
s1=Student()
print(s1.name) 
print(s1.age)        
print(s1.qualification) 
print(s1.mob) 
s1.eat()
s1.study()
