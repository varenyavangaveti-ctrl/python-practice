#tuple packing
a  = 10
b = 20
c = 30
d = 40
t = a,b,c,d
print(t)
#unpacking
t = (10,20,50,90)
a,b,c,d = t
print("a=", a, "b=", b, "c=", c,"d=",d)
#tuple comprehension
t = (10,20,30,40)
v = (2*x for x in t if x%2 == 0)
print(v)
for x in v:
    print(x)
#write a program to take a tuple of numbers from the keyboard and print the sum and average
t = eval(input("enter tuple of number"))
l = len(t)
sum = 0
for x in t:
    sum = sum+x
print("The sum:",sum)
print("The average:",sum/1)

