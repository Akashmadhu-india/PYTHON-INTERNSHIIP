import csv
print("enter the filename")
fname=input()
fptr=open(fname,"r")
row_num=int(input("enter the row_num:"))
reader=csv.reader(fptr)
next(reader)
for current_row,row in enumerate(reader,start=1):
        if(current_row==row_num):
                print(row)
                break
else:
        print("row number is out of range")        