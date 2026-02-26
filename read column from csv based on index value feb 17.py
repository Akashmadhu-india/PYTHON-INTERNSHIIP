import csv

print("Enter the filename:")
fname = input()
fptr = open(fname, 'r')
reader = csv.reader(fptr)

for row in reader:
    print(row[0],row[1],row[2])
