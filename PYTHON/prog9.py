#10Write a python program to find the simple and compound interests if p = 7000 , n = 5, & r = 2
from math import pow
p,n,r = 7000,5,2
s = p*n*r/100
c = p*pow(1+r/100,n)
print("simple_interest=",s,"\ncompound_interest=",c)
