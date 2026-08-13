# A dictionalry stores data as key value pair
employee = {
    "name": "Akash",
    "age": 24,
    "city": "Nagpur"
}
# Accessing Values

print(employee['name'])
print(employee["age"])

#Adding data
employee['salary']=24000

print(employee)

#Upating data
employee['city']='pune'

print(employee)

#removing data

del employee["age"]
  #or
employee.pop('city')

print(employee)

employee2={
    'name':'Akash'
}

#print(employee2['salary']) #KeyError: 'salary'

print(employee2.get('salary'))  #it will return None

# Also we can add default also
print(employee2.get("salary",0))
print(employee2)

# methods of dictionary
employee3 = {
    "name": "Akash",
    "age": 24,
    "city": "Nagpur"
}
print(employee3.keys()) #get all keys
print(employee3.values()) # get all Values

print(employee3.items()) #get all key- value pairs

#Looping Through a Dictionary

for key,value in employee3.items() :
    print(key,' : ' ,value)

#Nested Dictionary
# A dictionary can contain another dictionary.
employee4={
"name" :"Akash",
"contact": {
    "city":"Pune",
    "Country":"India"
},
"salary" :20000
     
 }  


# Accessing nested dict elemnts
print(employee4["contact"]['city'])
print(employee4)
print(employee4.items())


# 🚨 Very Important: List of Dictionaries
#This structure appears frequently with JSON/API data.

list_of_dict=[
    
  {"name": "priya",
   "age" : 24,
   "city":"pune"},

   {"name":"Akash",
    "age":26,
    "city":"Nanded"},

    {"name":"shivam",
     "age":25,
     "city":"Nagpur"}

]

print(list_of_dict[0]["name"])

for i in list_of_dict :
    print(i)

for i in list_of_dict :
    print(i ["name"])     #Remember use variable of loop