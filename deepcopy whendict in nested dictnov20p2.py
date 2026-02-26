student={"Name":"AK",
"Age":23
,"ph no":{"mob1":999,"mob2":888}
,"address":{"present address":"bangalore","permanent address":"chennai"}
}
print(student)
s1=student
student["ph no"]["mob1"]=777
print(student["ph no"]["mob1"])
print(s1)
s2=student.copy()
student["address"]["present address"]="hyd"
print(student["address"]["present address"])
print(s2["address"]["present address"])
print(s1["address"]["present address"])
print(student["address"]["permanent address"])

