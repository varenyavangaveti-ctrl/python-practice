#functions
#example1
def wish():
    print("Hello Goodmorning")
wish()
wish()
wish()
#parameters
def wish (name):
    print("Hello",name,"goodmorning")
wish("vidhathri")
wish("varenya")
#example2
def square(number):
    print("The square of the",number,"is",number*number)
square(2)
square(4)
#example3
def sum(x,y):
    return x+y
r = sum(10,20)
print("The sum is:",r)
print("the sum of 100,200 is:",sum(100,200))
#example4
def even_odd(x):
    if x%2 == 0:
       print("even=",x)
    else:
        print("odd=",x)
even_odd(4)
even_odd(198765)
#example5
def fact(num):
    if num == 0:
        result = 1
    else:
        result = num*fact(num-1)
    return result
num = int(input("enter value:"))    
print("The factorial of ",num ,"is",fact(num))
    
