from threading import Thread
import time
class NAMES(Thread):
    def run(self):
        names=["rama","sita","lakshmana","bharatha","shatrughna"]
        for name in names:
            print(name)
            time.sleep(3)
class NUMBERS(Thread):                        
    def run(self):
        for i in range(10):
            print(i)
            time.sleep(2)
class SUM(Thread):
    def run(self):
        a=10
        b=20
        c=a+b
        print("The sum is:",c)
        time.sleep(3)
n=NAMES()
N=NUMBERS()
s=SUM()
n.start()
N.start()
s.start()
n.join()
N.join()
s.join()
print("program ended")        
        