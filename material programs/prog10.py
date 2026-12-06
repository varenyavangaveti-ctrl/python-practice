#TUPLE DATASTRUCTURE
#Tuple creation
t = ()
print(type(t))
t = 10,20,30
print(type(t))
print(t)
t = (10,20,30)
print(type(t))
print(t)
#tuple function
l = [10,20,30,40]
s = tuple(l)
print(s)
r = tuple(range(1,11,2))
print(r)
#Accessing the elements
#By using index
t = tuple(range(1,11))
print(t)
print(t[0])
print(t[9])
print(t[-9])
print(t[-2])
#by using slicing
print(t[0:9])
print(t[9:7:-2])

