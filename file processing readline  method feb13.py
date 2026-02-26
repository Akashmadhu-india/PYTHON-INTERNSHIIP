print("enter the filename")
fname=input()
fptr=open(fname,"r")

#read line
data2=fptr.readline(15)
data3=fptr.readline()
data4=fptr.readline()
print(data2)
