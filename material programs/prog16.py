w = input("enter word ro search for vowels:")
s = set(w)
v ={'a','e','i','o','u'}
d = s.intersection(v)
print(d)
