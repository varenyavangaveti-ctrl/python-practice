#listcompreshensions
s =[x*x for x in range(1,11)]
print(s)
v = [2*x for x in range(1,11)]
print(v)
m = [x for x in range(1,20) if x%2 == 0]
print(m)
words = ["Balaiah","Nag","Venkatesh","Ram"]
s = [w[0] for w in words]
print(s)
num1 = [10,20,30,40]
num2 = [30,20,50,60]
num3 =[n for n in num1 if n not in num2]
print(num3)
#common elements in list
num4 =[ n for n in num1 if n in num2]
print(num4)
#write a program to display unique vowels present in the givenword
vowels = ['a','e','i','o','u']
word =input("enter the word to search vowels")
found = []
for letter in word:
    if letter in vowels:
        if letter not in found:
            found.append(letter)
              
print(found)
print("The no of different vowels in",word,"is",len(found))
