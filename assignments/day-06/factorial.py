'''
Author=Akash Pawar
Sprint-06
Assignment-05
Desc: Create functions  for factorial operations
'''
def factorial(num) :
 sum=1
 for i in range(1,num+1) :
    sum*=i
 return sum

result=factorial(10)

print("Factorial number of 10: ",result)