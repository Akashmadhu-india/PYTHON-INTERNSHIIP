print("enter the filename")
fname=input()
fptr=open(fname,"r")

#readlines
data1=fptr.readlines()
print(data1)