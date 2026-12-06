#write a program to find the net salary ta = 5%,it = 35%,pf = 5%,lic = 8%
ta,it,pf,lic = 5.0,35.0,5.0,8.0
basic,da,hra = [float(x) for x in input("enter values:").split()]
total = basic+ta+da+hra
ded = it+pf+lic
ns = total-ded
print("net_salary=",ns)
