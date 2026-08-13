'''
Author : Akash Pawar

sprint-08
Assignment: Students Record
desc:List Dictionary ops

'''
students=[
{"name":"Aman","marks":90},
{"name":"Baman","marks":72},
{"name":"Cbum","marks":81},
{"name":"Dora","marks":66},
{"name":"Elizabeth","marks":93}
]

for student in students :
    print(student)

for student in students :
    print(student["name"])   

for student in students :
    print(student ["marks"])     
total_marks=0
for student in students:
    total_marks  =total_marks+student["marks"]

print("Average marks: ",total_marks/5)    