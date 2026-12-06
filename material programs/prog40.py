#write a program to print the characters at odd and even postion
s = input("enter string:")
print("characters at even postion:",s[0::2])
print("The characters at odd position :",s[1::2])
#2nd way
s = input("enter string:")
i = 0
print("characters at even position:")
while i < len(s):
      print(s[i],end = " ")
      i = i+2
print()
i = 1
print("characters at odd position:")
while i < len(s):
     print(s[i],end = " ")
     i = i+2
#taking alternatively
s1 = input("enter first string:")
s2 = input("enter second string:")
output= " "
while i < len(s1) or j < len(s2):
      if i < len(s1):
          output = output+s1[i]
          i+=1
      if j < len(s2):
         output = output+s2[j]
         j+=1
print(output)

         
         
          
      
