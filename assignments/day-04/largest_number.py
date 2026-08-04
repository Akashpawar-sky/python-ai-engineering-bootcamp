'''Author: Akash pawar
Sprint:4
Assignments: 4
'''
First_number=int(input("Enter first number: "))
Second_number=int(input("Enter second number: "))       
Third_number=int(input("Enter third number: "))
if First_number>Second_number and First_number>Third_number:
    print("Largest number is: ", First_number)
elif Second_number>First_number and Second_number>Third_number:
    print("Largest number is: ", Second_number) 
else:
    print("Largest number is: ", Third_number)