#extend() function
list1 = [100,200,300,400,500]
list2 = [600,700,800,900,1000]
list1.extend(list2)
print(list1)
#example2
order1 = ["chicken ","mutton","fish"]
order2 = ["RC","KF","FO"]
order1.extend(order2)
print(order1)

#example3
order  = ["chicken","mutton","fish"]
order.extend("mushroom")
print(order)
#remove()
n = [10,20,30,40]
n.remove(10)
n.remove(40)
print(n)
#pop()
n = [10,20,30,40]
print(n.pop())
print(n.pop())
print(n)
#pop(index)
n = list(range(10))
print(n.pop(1))
print(n.pop(4))
print(n)




