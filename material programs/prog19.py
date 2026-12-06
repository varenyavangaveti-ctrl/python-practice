#pop()
d = {}
d['A'] = 100
d['B'] = 300
d['C'] = 500
print(d)
print(d.pop('A'))
print(d)
print(d.pop('B'))
#popitem()

s = {'A': 100, 'B': 300, 'C': 500}
print(s.popitem())
print(s)
print(s.popitem())
print(s)
#keys
s = {'A': 100, 'B': 300, 'C': 500}
print(s.keys())
for k in d.keys():
    print(k)
#values()
s = {'A': 100, 'B': 300, 'C': 500}
print(s.values())
for k in d.values():
    print(k)
#items
s = {'A': 100, 'B': 300, 'C': 500}
print(s.items())
for  k in s.items():
     print(k)
#copy()
s1 = s.copy()
print(s)
#set default
s = {'A': 100, 'B': 300, 'C': 500}
print(s.setdefault('D',700))
print(s.setdefault('A',900))
print(s)
print(s.get('A',900))
print(s)

    
    

