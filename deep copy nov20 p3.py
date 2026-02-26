import copy
student={
    "Name":"AK","Age":23,"ph no":{"mob1":999,"mob2":888},"address":{"present address":"bangalore","permanent address":"chennai"}
}



print(student)
s1=student
s2=copy.deepcopy(student)
student["ph no"]["mob1"]=777
print(student["ph no"]["mob1"])
print(s2["ph no"]["mob1"])
student["address"]["present address"]="hyd"
print(student["address"]["present address"])
print(s2["address"]["present address"])
print(s1)
print(s2)