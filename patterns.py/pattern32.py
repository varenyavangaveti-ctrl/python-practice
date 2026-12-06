n = int(input("enter no of rows:"))
for i in range(1,n+1):
    print(((chr(65+n-i))+" ")*(n+1-i))
