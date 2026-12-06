#SET DATA STRUCTURES
s = {10,20,30,40}
print(s)
print(type(s))
#example1
t = 10,20,30,40
s = set(t)
print(s)
print(type(s))
#example2
t = set(range(1,11))
print(t)
#Note
s = {}
print(type(s))
print(s)
#example3
s = set()
print(s)
print(type(s))
#IMPORTANT FUNCTIONS
#add()
s = {10,30,40,50}
s.add(20)
print(s)
#update
s = {10,20,30,40}
l1 = [30,50,70,90]
s.update(range(60,90))
print(s)
#example1
l ={10,20,40,60,80}
l1 = [30,50,70,90]
l.update(l1,range(1,10))
print(l)
#copy()
s = {10,20,30}
s1 = s.copy()
print(s1)






