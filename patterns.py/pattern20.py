n = int(input("enter no of rows:"))
for i in range(n):
    for j in range(i,n):
        print(" "*(n-i),end =" ")
    for j in range(1,i+1):
        print(n-j+1,end = " ")
    print()   
