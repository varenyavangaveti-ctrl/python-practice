#TRANVERSING THE LEMENTS OF LIST
#BY USING FOR LOOP
l = [10,20,30,10.34,True,"string"]
for x in l:
    print(x)
#BY USING WHILE LOOP
i = 0
n = list(range(0,10))
while i < len(n):
     print(n[i],end = " ")
     i+=1
#to display only even numbers
n = [0,1,2,3,4,5,6,7,8,9]
for n1 in n :
    if n1%2 == 0:
        print(n1,end = " ")
#display the elements in index wise
n = [0,1,10,2,20,3,67,7,89]
x = len(n)
for i in range(x):
    print(n,"the postive index is:",i,"and the negative index is:",i-x)
    



        
        
