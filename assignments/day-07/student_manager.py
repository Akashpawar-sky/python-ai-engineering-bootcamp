
'''Author : Akash Pawar
Sprint:07
Assignment:Student Manager 
desc:List operation perform'''

from turtle import st


students=['Akash','Vikas','Vidhi','Rakhi','Kiran']
print("Original")
for i in students:
  print(i)

print("after appending")
students.append("New Joiner")
for i in students:
  print(i)

print("after inserting")
students.insert(3,'Dnanu') 

for i in students:
  print(i)

print("after removing")
students.remove("Vidhi")
for i in students:
  print(i)

print("after popping")
students.pop()
for i in students:
  print(i)



