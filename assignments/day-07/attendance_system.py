'''
Author : Akash Pawar
Sprint:07
Assignment:Attendace system
desc:List operation perform

'''
total=int(input("How many students are present :"))
students=[]

for i in range(total) :
   students.append(input("Enter your name: "))

print("Students Present Today: ")
for i in students:
   print(i)
      