import csv

print("Enter the filename:")
fname = input()
fptr = open(fname, 'r')
reader = csv.reader(fptr)
header=next(reader)
for row in reader:
    print(" ".join(row))
