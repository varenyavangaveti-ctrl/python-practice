#random function
from functools import *
l = [10,30,90,80]
l1 = reduce(lambda x,y : x+y, l)
print(l1)
#example2
from functools import *
result = reduce( lambda x,y :x+y ,range(1,101))
print(result)
#everything is an object
def f1():
    print("hello")
print(f1)
print(id(f1))
#function aliasing
def wish(name):
    print("hello",name, "gudmrg")
greeting = wish
print(id(wish))
print(id(greeting))
wish("varenya")
wish("vidhathri")
#example2
def wish(name):
    print("hello",name,"how are u")
greeting = wish
del wish
#wish("abdul")
greeting("abdul")
#nested functions
def f1():
    def inner(a,b):
        sum = a+b
        avg = sum/2
        print("sum=",sum)
        print("avg=",avg)
        print()
        inner(1000,8970)
        inner(99876,86532)
f1()        
    
