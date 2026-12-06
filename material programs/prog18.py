#clear()
d = {100:"durga",200:"ravi",300:"shiva"}
print(d)
d.clear()
print(d)
#del d
d = {100:"durga",200:"ravi",300:"shiva"}
print(d)
del d
#print(d)
#Important functions
#get()
d = {100:"durga",200:"ravi",300:"shiva"}
print(d[100])
print(d[200])
print(d[400])
print(d.get(400))
print(d.get(100,"guest"))
print(d.get(400,"abdul"))
