def welcome() :     #funtction without parameters
 print("Welcome")



welcome()
welcome()  #calling the function
welcome()  


# syntax

def function_name() :
 print("function ")


function_name()


#with parameters

def greet1(name) :
 print(f'hello {name}')


greet1('rahul')
greet1('Akash')

#return  
def normal():
  print(5+7)

normal()  


def return_fun():
  return 6+7


print(return_fun())



def addition(a,b):
 return a+b


result=addition(12,13)
print(result)


#Local variable

def test():
  age=25

#Global variable 

company_name='SkyAiLabs'


#deafualt parameters

def greet(name="guest"):
   print(name)

greet()   #both workout
greet("Akash") #bot work