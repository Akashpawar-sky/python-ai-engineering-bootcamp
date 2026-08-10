'''
Author : Akash Pawar
Sprint:07
Bonus challenge: sorting lists
desc:sort lists without using sort method
not doen by me

'''

list1 = ["akash", "aman", "aarav", "vikas"]

# bubble sort method 
for j in range(len(list1)):
    for i in range(len(list1) - 1):
        if list1[i] > list1[i + 1]:
            temp = list1[i]
            list1[i] = list1[i + 1]
            list1[i + 1] = temp
print(list1)
      
