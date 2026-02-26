print("enter the filename")
fname=input()
fptr=open(fname,"w")
for i in range(5):
    print("enter the name")
    data=input()
    fptr.write(data+"\n")
fptr.close()
print("5 names are written to text file")    