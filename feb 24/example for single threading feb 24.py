import time
class Demo:
    def print_names(self):
        names=["rama","sita","lakshmana","bharatha","shatrughna"]
        for name in names:
            print(name)
            time.sleep(3)
    def print_numbers(self):
        for i in range(10):
            print(i)
            time.sleep(2)
    def sum(self):
        a=10
        b=20
        c=a+b
        print("The sum is:",c)
        time.sleep(3)
d=Demo()
d.print_names()
d.print_numbers()
d.sum()
print("program ended")        
        