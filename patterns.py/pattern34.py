#model2
n = int(input("enter no of rows:"))
for i in range(1,n+1):
    print("  "*(i-1),end = " ")
    for j in range(65,66+n-i):
        print(chr(j),end = " ")
    print()    
