#string data structures
#important programs
s = input("enter string:")
print(s[::-1])
#2nd way
s = input("enter string:")
l = reversed(s)
print(l)
for x in l:
    print(x,end= " ")
#3rd way
s = input("enter string:")
i = len(s) -1
target =' '
while i >= 0:
    target = target+s[i]
    i = i-1
print(target)
#write  a program to reverse of words
s = input("enter string:")
l = s.split()
l1 = []
i = 0
while i >= 0:
    l1.append(l[i])
    i = i-1
output = '' .join(l1)
print(output)
#write  a program to reverse of words
s = input("enter string:")
l = s.split()
i = len(s) -1
l1 = []
while i >=  0:
    l1.append(s[i][::-1])
    i = i-1
output = ''.join(l1)
print(output)
    
    
