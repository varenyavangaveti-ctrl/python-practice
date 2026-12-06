#Write a python program to find biggest in the given three numbers
a,b,c =[eval(x) for x in input("enter a,b,c values:").split()]
if a > b and a > c:
   print(a,"is greater")
elif b > c:
    print(b,"is greater")
else:
    print(c,"is greater")
#lambda function
s =(lambda a,b,c : a if a > b and a > c else b if b > c else  c)
print("The biggest of three numbersof10,20,30:",s(10,20,30))
