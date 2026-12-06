#Mathematical operators
t1 = 'v','a','r','e','n','y','a'
t2 = 'v','a','n','g','a','v','e','t','i'
t3 = t1+t2
print(t3)
#repetition operator
t1 = (True,False)
t2 = t1*5
print(t2)
#Importantfunctions of tuple
#len()
n = tuple(range(1,78))
print(len(n))
#count()
t = (10,10,20,20,30,50,70,10,30)
print(t.count(10))
print(t.count(20))
print(t.count(30))
print(t.count(50))
#index()
t = (10,10,20,20,30,50,70,10,30)
print(t.index(10))
print(t.index(30))
print(t.index(50))
#sorted
t =tuple(range(90,70,-1))
t1 =sorted(t)
print(t1)
#min and max
t = (40,30,90,100)
print(min(t))
print(max(t))


