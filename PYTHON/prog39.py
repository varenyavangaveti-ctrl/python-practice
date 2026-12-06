# Write a python program to find biggest in the given two numbers
'''
a,b = [eval(x) for x in input("enter a,b values:").split()]
if a > b:
    print(a,"is greater")
else:
    print(b,"is greater")
'''    

#lambda function
s = (lambda a,b: a if a > b else b)
print("The biggest of 10,20:",s(10,20))
print("The biggest of 1000,800:",s(1000,800))







