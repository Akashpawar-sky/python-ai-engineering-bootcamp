'''
Author: Akash Pawar
Sprint:07
Topic : practice 
'''
 # List:
  # List is collection of multiple values stored in single variable

from math import pi


Student1="Akash"
Student2="Rahul"
Student3="Priya"

# instead
students=['Akash','Rahul','Priya']
print("Accessing lists element via index number")
print(students[0])
print(students[1])
print(students[2])

print("Accesing Elemnts via Negative index ")
print(students[-1]) #negative starts from -1 i.e. last index element
print(students[-2])
print(students[-3])

#Slicing :Last index excluded.
students2=['Akash','Rahul','Priya','vikas','Bramha']
#            0       1      2        3       4
print("Slicing index ")
print(students2[1:4])

#append() opeartion =only at last
print("Append")
students2.append("Smriti")

print(students2[-1])   #last elemnt in list

#insert ():at any position
print("insert at any position")
students2.insert(0,'GenZ')
print(students2[0])

#remove() :particula elemnet by name
print("remove ")
students2.remove("GenZ")
print(students2[0])

#pop ():remove last item
print(students2[-1],"  last itme befor pop")
#students2=['Akash','Rahul','Priya','vikas','Bramha','Smriti']

students2.pop()
print(students2[-1],"  last itme after pop")

# But pop() can also take an index:

students.pop(1)

#So remember:

 # remove(value)
 # pop(index)


# len(): returns length

print("len() return length")
print(len(students2))

#looping on lists
print("looping on lists")

for i in students2 :
    print(i)

#Tuple :cannot change

#Lists
cities1=["nagpu","pune"]

#tuple
cities2=("Nagpur","pune")
print(cities2[-1])
