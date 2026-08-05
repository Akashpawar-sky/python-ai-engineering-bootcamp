'''
Author: Akash Pawar
Day-05
TAsk: Bones challenge

'''


while True:
   choice=int(input("1.Addition\n 2.Substraction\n3.Exit \n"))
   if choice==3 :
      break
   elif choice==1:
      first_number=int(input("Enter first number: "))
      Second_number=int(input("Enter second number: "))
      print('Addition of two number' ,first_number+Second_number)
   elif choice==2:
          first_number=int(input("Enter first number: "))
          Second_number=int(input("Enter second number: "))
          print('Substraction of two number' ,first_number-Second_number)  