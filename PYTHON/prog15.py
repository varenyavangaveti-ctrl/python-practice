#Write a python program to find the simple and compound interests by reading the each value from a separate line
#simple interest
from math import pow
p = eval(input("enter p value:"))
n = eval(input("enter n value:"))
r = eval(input("enter r value:"))
print("simple_interest=",(p*n*r)/100)
print("compound_interest=",p*pow(1+r/100,n))
