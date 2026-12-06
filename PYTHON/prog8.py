#Write a python program to find the compound interest if p = 5000 , n =4 , r = 3
from math import pow
p,n,r = 5000,4,3
compound_interest =p*pow(1+r/100,n)
print("compoundinterest=",compound_interest)
