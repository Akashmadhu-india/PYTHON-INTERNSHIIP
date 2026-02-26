from threading import Thread
import time  
class VLC(Thread):
    def run(self):
        print("Playing VLC application opened")
        time.sleep(3)
class Viedo(Thread):
    def run(self):
        print("Playing Viedo application playing")
        time.sleep(3)  
class Audio(Thread):
    def run(self):
        print("Playing Audio application playing")
        time.sleep(3)
class Progress(Thread):
    def run(self):
        print("Playing Progress application bar activated")
        time.sleep(3) 
class Volume(Thread):
    def run(self):
        print("Playing Volume application increasing")
        time.sleep(3)
v1=VLC()
v2=Viedo()
v3=Audio()
v4=Progress()
v5=Volume()
v1.start()
v2.start()
v3.start()
v4.start()
v5.start()
print("All applications are playing")        
