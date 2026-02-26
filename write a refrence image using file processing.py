fptr=open("car.png","rb")
data=fptr.read()
fptr1=open("newcar.png","wb")
fptr1.write(data)
fptr1.close()
fptr.close()

print("reference image as created")