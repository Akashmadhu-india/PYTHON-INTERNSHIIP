fptr=open("emp.txt","r")
print(fptr.name)
print(fptr.mode)
print(fptr.writable())
print(fptr.readable())
print(fptr.closed)
fptr.close()
print(fptr.closed)


