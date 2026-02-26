fptr=open("text.txt","rb")
data=fptr.read()
print(data)
for byte in data:
    print(format(byte,"08b"),end=" ")