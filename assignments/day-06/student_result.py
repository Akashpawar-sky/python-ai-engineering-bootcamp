'''
Author=Akash Pawar
Sprint-06
Assignment-03
Desc: Create function  for Student result
'''

def calculate_average(mark1,mark2,mark3):
    return (mark1+mark2+mark3)/3

average=calculate_average(90,75,80)

if average >=90 :
    print(f"Average: {average} Grade:  A")
elif average >=80 :
    print(f"Average: {average} Grade:  B")  
elif average >=70 :   
    print(f"Average: {average} Grade:  C") 
elif average >=60 :   
    print(f"Average: {average} Grade:  D")  
else :
    print(f"Average: {average} Grade:  fail")     
