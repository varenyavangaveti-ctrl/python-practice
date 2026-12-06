def display(*kwargs):
  for k,v in kwargs.items():
     print(k,"=",v)
#display(n1 = 10,n2 = 20,n3 = 40)
#case study
def f1(arg1 = 10,arg2 = 40,arg3 = 70):
    print(arg1,arg2,arg3)
f1(10,20,arg3 = 30)
f1(10,arg3 = 20,arg2 =300)
f1(arg3 = 1000,arg2 = 100)
#Types of variables
#global
a = 10
def f1():
    print(a)
def f2():
    print(a)
f1()
f2()
#local
def f1():
  a = 777
  print(a)
def f2():
    print(a)
f1()
f2()
#global keyword
a = 10
def f1():
    global a
    a = 777
    print(a)
def f2():
    print(a)
f1()
f2()
#note
a = 100
def f1():
    a = 200
    print(a)
    print(globals()['a'])    
  
 
