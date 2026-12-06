#list data structures
#creation of list objects
list = []
print(type(list))
print(list)
#type 2
list = [10,20,30]
#dynamic input
list = eval(input("enter list:"))
print(list)
print(type(list))
#list function
l = list(range(0,10))
print(l)
print(type(l))
#example1
s = "naresh"
l = list(s)
print(l)
print(type(l))
#split function
s = "learning python is very easy"
l = s.split()
print(l)

#ACCESSING THE ELEMENTS OF LIST
#by usinf index
list = [10,20,30,40]
print(list[0])
print(list[2])
print(list[-3])
print(list[-1])
#by using slicing
n = [1,2,3,4,5,6,7]
print(n[2:7])
print(n[4::2])
print(n[3:7:2])
print(n[8:2:-2])



