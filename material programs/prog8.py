#Membership operators
n = [10,20,30,40]
print(10 in n)
print(10 not in n)
print(50 in n)
print(60 not in n)
#clear()
n = [10,20,30,40]
print(n)
n.clear()
print(n)
#nestedlists
n =[10,20,[30,40]]
print(n)
print(n[0])
print(n[1])
print(n[2][0])
print(n[2][1])
#Nested list as matrix
n =[10,20,[30,40]]
print(n)
print("elements by row wise:")
for i in n:
    print(i)
print("Elements are in matrix style")
for i in range(len(n)):
    for j in range(len(n[i])):
        print(n[i][j],end = " ")
    print()        
    
    
