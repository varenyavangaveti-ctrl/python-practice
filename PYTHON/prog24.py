#write a program to find the net salary
basic,ta,da,hra = [eval(x)for x in input("enter values:").split()]
it, pf, lic =[eval(x)for x in input("enter values:").split()]
total = basic+ta+da+hra
ded = it+pf+lic
net_salary = total - ded
print("net_salary=",net_salary)
