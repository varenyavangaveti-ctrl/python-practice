#programs
#write a program to find the no of occurances of given string
word = input("enter a word:")
d = {}
for x in word:
   d[x] = d.get(x,0)+1
   print(d)
for k,v in d.items():
    print(k,"occured",v,"no of times")
#    
