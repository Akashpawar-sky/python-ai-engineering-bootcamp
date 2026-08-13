'''
Author : Akash Pawar

sprint-08
Assignment: Dictionary methods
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

print(employee.keys())
print(employee.values())

print(employee.items())

print(employee.get("salary"))
print(employee.get("email"))
print(employee.get("email","akash@gmail.com"))


for key,value in employee.items() :
    print(key, "  ", value)