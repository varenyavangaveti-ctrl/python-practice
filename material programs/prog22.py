#Returning multiple values
def sum_sub(a,b):
    sum = a+b
    sub = a-b
    return sum,sub
x,y = sum_sub(100,200)
print("The sum is:",x)
print("The sub is:",y)
#example2
def calc(a,b):
    sum = a+b
    sub = a-b
    mul = a*b
    div = a/b
    return sum,sub,mul,div
t = calc(100,200)
print("THe results :",t)
#types of arguments
def sub(a,b):
    print(a - b)
sub(100,200)
sub(1000,9900)
#2
def wish(name,msg):
    print("hello",name,msg)
wish(name = "ravi",msg = "gudmorning")
wish("Durga",msg = "gudmrg")
#3
def sum(*n):
    sum = 0
    for n1 in n:
        sum =sum + n
    print("The sum =",sum)
sum(100,200)
sum(900,897,679)
#example 2
def f1(n1,*s):
    print(n1)
    for s1 in s:
        print(s1)
f1(10,20,30,40,90)
#example 3
def f1(*s,n1):
    print(n1)
    for n in n1:
        print(n1)
f1(10,20,30,40,n1 = 100)        


    
