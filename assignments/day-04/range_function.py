'''
Author: Akash Pawar
Day: 04
Topic: Loops in Python
  range() function is used to generate a sequence of numbers. It can take one, two, or three arguments:

for variable in sequence:
    # code

'''

for i in range(5):
    print("Welocome to Python Learning !")
    print(i)

for i in range(100,120):   #it only prints till 119 
    print(i)    


for i in range(10,0,-1):  #it prints from 10 to 1
    print(i)   

for i in range(10,20,2):  #it prints from 10 to 19 with step of 2
    print(i)  


for i in range(ord('A'), ord('Z')):
    print(chr(i))  #it prints from A to Z but not Z because the range is exclusive of the stop value

for i in range(ord('a'), ord('z')):
    print(chr(i))  #it prints from a to z but not z because the range is exclusive of the stop value

for i in range(ord('A'), ord('Z'),2):   #it prints from A to Z with step of 2
    print(chr(i))

for i in range(1, 11):
    print(f"5 x {i} = {5*i}")  #it prints the multiplication table of 5    

for i in range(0, 11):
    print(f"2  ** {i} = {2**i}")  #it prints the powers of 2