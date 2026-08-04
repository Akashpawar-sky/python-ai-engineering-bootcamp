'''
Author: Akash pawar
Sprint:3
Topic: input and operators


'''
#🐞 Bug of the Day
age=input("Enter your age: ")
print(type(age)) #by default input function takes input as string
#print(age+5)   //TypeError: can only concatenate str (not "int") to str

age=int(input("Enter your age: ")) #typecasting to integer
print(type(age))
print(age+5) #now it will work fine

#Arithmetic Operators
print("#Arithmetic Operators")

print(10 + 5) #addition
print(10 - 5)  #Subtraction
print(10 * 5) #multiplication
print(10 / 5) #division
print(10 % 3) #modulus
print(2 ** 3) #power
print(10 // 3) #floor division

#Assignment Operators
print("#Assignment Operators")
x = 10

x += 5 #15
x -= 5 #10
x *= 5 #50
x /= 5 #10

#Comparison Operators   returns boolean value True or False
print("#Comparison Operators")
print(10 > 5) #greater than
print(10 < 5) #less than    
print(10 == 5) #equal to
print(10 != 5) #not equal to
print(10 >= 5) #greater than or equal to
print(10 <= 5) #less than or equal to  


#Logical Operators returns boolean value True or False
print("#Logical Operators")

print(10 and 5) #logical and returns 5 because both are true
print(10 or 5) #logical or returns 10 because the first operand is true
print(not 10) #logical not returns False





print(10 is 5) #identity operator
print(10 is not 5) #identity operator




print(10 in [1, 2, 3, 4, 5]) #membership operator
print(10 not in [1, 2, 3, 4, 5]) #membership operator