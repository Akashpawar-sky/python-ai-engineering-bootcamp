'''
Author : Akash Pawar

sprint-08
Assignment: employee details
desc:Dictionary ops

'''
employee={

    "name":"Akash",
"age":26,
"city":"Nagpur",
"department":"Cs",
"salary":15000,
"experience":5
}

for key ,value in employee.items():
    print(key, " ", value)

employee["email"]="akas@mail"   
for key ,value in employee.items():
    print(key, " ", value)

print()
employee["city"]='Mumbai'
for key ,value in employee.items():
    print(key, " ", value)

del employee["experience"]    
print()
employee["city"]='Mumbai'
for key ,value in employee.items():
    print(key, " ", value)

employee.pop("age")    
print()
employee["city"]='Mumbai'
for key ,value in employee.items():
    print(key, " ", value)