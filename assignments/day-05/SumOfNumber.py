'''
Author: Akash Pawar
Day: 05 
Assignment: 3 Sum of numbers

'''
number = int(input("Enter a number to find the sum of numbers from 1 to that number: "))
sum = 0
for i in range(1, number+1):
    sum += i
print("The sum of numbers from 1 to", number, "is:", sum)
