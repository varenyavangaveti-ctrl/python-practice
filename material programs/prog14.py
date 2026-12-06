#pop()
s = {40,10,30,20}
print(s)
print(s.pop())
print(s)
#remove
s = {40,10,30,20}
s.remove(10)
print(s)
s.remove(50)
print(s)
#discard
s = {40,10,30,20}
s.discard(30)
print(s)
s.discard(60)
print(s)
#clear()
s = {10,20,30}
s.clear()
print(s)
#Mathametical operations
#union()
x = {10,20,30,40,50}
y ={30,40,50,60}
print(x.union(y))
print(x|y)
#intersection
x = {10,20,30,40}
y = {30,40,50,60}
print(x.intersection(y))
print(x & y)
#difference()
x = {10,20,30,40}
y = {30,40,50,60}
print(x.difference(y))
print(x - y)
print(y - x)




