'''
Author: Akash pawar
Sprint-08
Assignment: Employee search
Desc: Uses of list,dictionsray loops 

'''
employee=[

    {"name":"Aman","department":"cs","salary":300000},
     {"name":"Chaman","department":"Peace","salary":100000},
      {"name":"Vatan","department":"Defence","salary":1000000},
       {"name":"Gunjan","department":"advertisement","salary":35000},
        {"name":"Sivam","department":"Religos","salary":25000},
         {"name":"Dolly","department":"hr","salary":1000}
]
Emp_serach=input("Entre Name to search details:")


found=False
for emp in employee :
    if Emp_serach==emp["name"] :
     print("Employee Name : ",emp["name"],
            "\n", "Department: ", emp["department"] ,
           "\n","Salary :", emp["salary"])
     found=True
     break

if  found==False :  # if not found :    we can write this way also
   print("employee not found")  #this need to be 

    