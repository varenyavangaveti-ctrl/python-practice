#symmetric difference
x = {10,20,30,40}
y = {30,40,50,60}
print(x.symmetric_difference(y))
print(x ^ y)
print(y ^ x)
#membership operators
s = set("durga")
print('u' in s)
print('d' not in s)
print('z' not in s)
#set comprehension
s = {x*x for x in range(1,29) if x%2 == 1}
print(s)
#not support slicing and indexing
#x = {10,20,30,40}
#print(x[0])
#print(x[1:3])
#write a program to eliminate duplicate values
#APPORACH-1
l = eval(input("enter value:"))
s = set(l)
print(s)
#2
l = eval(input("enter values:"))
l1 = []
for x in l:
    if x  not in l1:
        l1.append(x)
        print(l1)
# wrie a program to different vowels
s = input("enter word to search for vowels:")
l = set(s)
v = {'a','e','i','o','u'}
l1 = []
for x in l:
     if x in v:
        if x not in l1:
           l1.append(x)
           print(l1)
print("The different vowels in ",s, "are", l1)
     
        
