#Aliasing and cloning of list
x = [10,20,30,70,80]
y = x
print(id(x))
print(id(y))
y[1] = 777
print(x)
print(y)
#by using slicing operator
x = [10,20,30,40]
y = x[:]
print(y)
print(x)
y[1] = 567
print(x)
print(y)
#by using copy()
a = [10,20,30,40]
b = a.copy()
print(b)
a[0] = 15
print(b)
print(a)
