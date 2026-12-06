#Write a python  program to find to find an employee net salary
basic,ta,da,hra = [eval(x) for x in input("enter values:").split()]
lic,pf,it = [eval(x) for x in input("enter values:").split()]
total = basic+ta+da+hra
ded = lic+pf+it
net_salary = total -ded
print("employee's netsalary:",net_salary)
