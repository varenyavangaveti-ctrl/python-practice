#recersive functions
def fact (num):
    if num == 0:
        result = 1
    else:
        result = num*fact(num -1)
    return result
num = int(input("enter value:"))
print("The factorial is :",fact(num))
#Anonymous functions(nameless functions)
#lambda function
s = (lambda x :x*x)
print("The square of 5 :",s(5))
print("The square of 39 :",s(39))
#example2
s = lambda x,y : x+y
print("sum of (900,300):",s(900,300))
print("sum of (1000,4567):",s(1000,4567))
#example 3
max = lambda x,y: x if x > y else y
print("max of (199986,23451):",max(199986,23451))
#filterfunction
l = [10,30,20,40]
l1 = list(filter(lambda x : x%2 == 0,l))
print(l1)
l2 = list(filter(lambda x : x%2 == 1,l))
print(l2)
#map function
l = [0,2,4,6,8]
s = list(map(lambda x : 2*x,l))
print(s)
#example 2
l = [1,2,3,4,5]
s = list(map(lambda x : x*x,l))
print(s)
#should have same length
l1 = [1,2,3,4,5]
l2 = [6,7,8,9,10]
s = list(map(lambda x,y: x*y,l1,l2))
print(s)



