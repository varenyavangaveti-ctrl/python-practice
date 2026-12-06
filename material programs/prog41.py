#sorted the characters
s = input("enter string:")
s1 = s2 = output =''
for x in s:
    if x.isalpha():
        s1 =s1+x
    else:
        s2 = s2+x
for x in sorted(s1):
    output = output+x
for x in sorted(s2):
    output=output+x
#remove duplicates
s = input("enter string:")
l = []
for x in s:
    if x not in l:
        l.append(x)
output = ''.join(l)
print(output)
#find the no of occurances
s = int(input("enter string:"))
d = {}
for x in s:
    if x in d.keys:
       result = d.get(0,1)+1
    else:
        result = 1
for k,v in d.items():
    print(k, "=",v)
#
s = input("enter string:")
l = s.split()
l1 = []
i = 0
while i < len(s):
     if x%2 == 0:
        l1.append(l[i])
     else:
         l1.append(l[i][::-1]
output = ''.join(l1)
print(output)                   
                   
                   
                   
