'''
Author: Akash Pawar
Day: 05
Mini Project: Student Attendance System
'''
Student_list = [] #list to store the names of students present in the class
Number_of_students = int(input("How many student are present in the class: "))

for i in range(Number_of_students):
    student_name = input("Enter the name of student: ")
    Student_list.append(student_name)  #list.append() method is used to add the name of student in the list

print("Todays attendance is: ")
for student in Student_list:     #printing the names of students present in the class using for loop
    print(student)