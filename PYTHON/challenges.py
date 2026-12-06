#Challenge 1: Sum of Elements
sum = 0
numbers = [10,20,30,40]
for x in numbers:
    sum = sum+x
    print("sum=",sum)
#Challenge 2: Find the Largest Number
list = [10,20,30,40]
found = []
big = 0
for x in list:
    if x > big:
       found.append(x)
print("largest=",x)
#Challenge 3: Count Even and Odd Numbers
numbers = [2, 5, 8, 7, 9, 10]

odd = []
even = []

for x in numbers:
    if x % 2 == 1:
        odd.append(x)
    else:
        even.append(x)

print("Odd numbers:", odd)
print("Even numbers:", even)

print("Odd count =", len(odd))
print("Even count =", len(even))
#Challenge 4: Reverse a List
list = [10,40,80,90]
reverse = []
for i in range(len(list),-1,-1):
    reverse.append(list[i])
    print(i)
        
    


    






    


