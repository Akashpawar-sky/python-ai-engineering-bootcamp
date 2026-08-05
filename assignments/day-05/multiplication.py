'''
Author: Akash Pawar
Day: 05 
Assignment: 2 mulitplication table
'''
number = int(input("Enter a number to print its multiplication table: "))
for i in range(1, 11):
    print(number, "x", i, "=", i*number)  #it prints the multiplication table of the given number
  #  print(f"{number} x {i} = {number*i}")  #it prints the multiplication table of the given number