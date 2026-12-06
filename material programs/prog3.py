#important functions of list
#len()
n = [10,20,30,40,50]
print(len(n))
#count()
n = [1,1,2,2,3,3,5,5,5,6,6]
print(n.count(1))
print(n.count(3))
print(n.count(2))
print(n.count(5))
#index
n = [1,2,2,2,3,3]
print(n.index(1))
print(n.index(2))
print(n.index(3))
#manipulating the elements of list

#append()

l= []
list.append("A")
list.append("B")
list.append("C")
list.append(1)
list.append(True)
print(l)

#insert
n = [1,2,3,4,5]
n.insert(1,888)
n.insert(0,999)
print(n)
#example2
n = [10,20,30,90,80]
n.index(10,100)
n.index(-10,999)
print(n)

#to add all elements to list up to 100 which are divisible by 10
l = []
for l1 in range(101):
    if l1%10 == 0:
        l.append(l1)
        print(l)


