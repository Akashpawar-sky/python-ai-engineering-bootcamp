'''

Use a while loop when you don't know how many times something should repeat.
'''

count = 1
while count <= 10:
    print(count)
    count += 1   #gives the output from 1 to 10

count = 'A'
while count <= 'Z':
    print(count)
    count = chr(ord(count) + 1) #gives the output from A to Z


for i in range(1, 11):
    print(i)
    break  #it will break the loop after the first iteration and print only 1    


for i in range(1, 11):
    if i == 5:
        break  #it will break the loop when i is 5 and print only 1 to 4
    print(i)    

for i in range(1, 11):
    if i == 5:
        continue  #it will skip the iteration when i is 5 and print only 1 to 4 and 6 to 10
    print(i)   


    #infinite loop
    while True:
        print("This is an infinite loop")
        break  #it will break the loop after the first iteration and print only once