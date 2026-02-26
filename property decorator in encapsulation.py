class student:
    def __init__(self):
        self.__name=""
    @property
    def dataAccess(self):
        return self.__name
    @dataAccess.setter
    def dataAccess(self,value):
        self.__name=value   
s1=student()
s1.dataAccess="John"
msg=s1.dataAccess
print(msg)        