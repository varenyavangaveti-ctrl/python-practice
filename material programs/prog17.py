#Dictionary datastructures
d = {}
d[100] = "Durga"
d[200] = "shiva"
d[300] = "ravi"
print(d)
#Access the data
d = {100:"durga",200:"ravi",300:"shiva"}
print(d[100])
print(d[300])
#print(d[400])
#before access use in operator not get an error
print (400 in d)
#write a program to enter name and percentage marks in a dictionary
rec = {}
n = int(input("enter no of students:"))
i = 1
while  i < n:
    name  = input("enter student name:")
    marks  = int(input("enter student marks:"))
    rec[name] = marks
    i+=1
    print("name of the student:",name,"student marks:",marks)
#update
d = {100:"durga",200:"ravi",300:"shiva"}
d[400] = "Abdul"
d[500] = "varenya"
print(d)
d[100] = "vidhathri"
print(d)
#delete elments
#del d[key]
d = {100:"durga",200:"ravi",300:"shiva"}
print(d)
del d[100]
print(d)
del d[300]
print(d)

