#Write a python program to find an employee net salary if basic=10000, ta=700, da=1200, hra=3000,  it=1000, pf=500 and lic=800
basic,ta,da,hra = 10000,700,1200,3000
it,pf,lic = 1000,500,800
total = basic+ta+da+hra
ded = it+pf+lic
net_salary = total - ded
print("netsalary of the employee:",net_salary)
