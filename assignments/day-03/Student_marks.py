'''
Author: Akash pawar
Sprint:3    
MiniProject: Student Marks calculator
'''
name=input("Enter your name: ")
subject1=int(input("Enter marks of subject 1: "))
subject2=int(input("Enter marks of subject 2: "))
subject3=int(input("Enter marks of subject 3: "))

total_marks=subject1+subject2+subject3
average=(total_marks/3)
print("Total marks of ", name, " is: ", total_marks)
print("Average marks of ", name, " is: ", average)
