print("enter the filename")
fname=input()
fptr=open(fname,"r")

#read bytes
data2=fptr.read(15)
print(data2)