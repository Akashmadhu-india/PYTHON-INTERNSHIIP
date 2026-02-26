emp_id=[101,102,103,104]
emp_name=["uma","numa","varun","arun"]
emp_salary=[10000,11000,30000,12000]
emp_addr=["bang","mys","mang","gul"]
info1=list(zip(emp_id,emp_name,emp_salary,emp_addr))
res=dict(zip(emp_id,info1))
print(res)
