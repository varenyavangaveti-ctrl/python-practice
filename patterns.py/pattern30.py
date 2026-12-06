n = int(input("enter no of rows:"))
for i in range(1,n+1):
    print(" "*(i-1)+(str(n+1-i)+" ")*(n+1-i))
    print()
