import csv

print("Enter the filename:")
fname = input()
fptr = open(fname, 'a',newline='')
w = csv.writer(fptr)
w.writerow(["eid", "ename", "esalary", "edes", "eadd"])
for i in range(5):
    print("\nEnter details for employee", i+1)
        
    eid = (input("Enter the employee id: "))
    ename = input("Enter the employee name: ")
    esalary = (input("Enter the employee salary: "))
    edes = input("Enter the employee designation: ")
    eadd = input("Enter the employee address: ")
        
    w.writerow([eid, ename, esalary, edes, eadd])
fptr.close()
print("5 employee details are inserted in CSV file.")
