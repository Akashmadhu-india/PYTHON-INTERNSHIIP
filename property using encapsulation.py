class student:
    def __init__(self):
        self.__name1 = ""
        self.__name2 = ""

    # First property
    def getter1(self):
        return self.__name1
    def setter1(self, value):
        self.__name1 = value
    setget = property(getter1, setter1)

    # Second property
    def getter2(self):
        return self.__name2
    def setter2(self, value):
        self.__name2 = value    # ❌ removed the 'return' before assignment
    getset = property(getter2, setter2)

# Object creation
s = student()

# Assign values using the property
s.setget = "hello"
s.getset = "world"

# Access values
res1 = s.setget
print(res1)
print(s.getset)
