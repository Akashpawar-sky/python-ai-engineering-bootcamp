'''
Author: Akash Pawar
Date: 2024-08-03
Topic: Data Types
Description: This script demonstrates the use of different data types in Python, including integers, floats,


'''

name = "Akash"
age = 24
height = 5.9
is_student = True
salary = None

print(type(name))      # <class 'str'>
print(type(age))       # <class 'int'>      
print(type(height))    # <class 'float'>
print(type(is_student)) # <class 'bool'>
print(type(salary))    # <class 'NoneType'>    

age = "24"
age=int(age) # Convert string to integer
print(type(age))  # <class 'int'>


price=250
price=float(price) # Convert integer to float
print(type(price))  # <class 'float'>

height=5.9
height=int(height) # Convert float to integer
print(type(height))  # <class 'int'>   value will be 5 because it truncates the decimal part

mark=95
mark=str(mark) # Convert integer to string
print(type(mark))  # <class 'str'>   value will be '95' as string
