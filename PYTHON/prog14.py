#Write a python program to find the simple and compound interests by reading the all values from a single line.
from math import pow
p,n,r = [eval(x) for x in input("enter p,n,r values:").split()]
s = p*n*r/100
c =p*pow(1+r/100,n)
print("simple_interest=",s,"\ncompound_interest=",c)
