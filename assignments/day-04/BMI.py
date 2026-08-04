'''
Author: Akash pawar
Sprint:4
Bonus Challenge: BMI Calculator
'''
height=float(input("Enter your height in meters: "))
weight=float(input("Enter your weight in kilograms: "))
bmi=weight/(height**2)
if bmi<18.5:
    print("bmi",   bmi, "You are underweight")
elif bmi>=18.5 and bmi<24.9:
    print("bmi", bmi, "You are normal weight")  
elif bmi>=25 and bmi<29.9:
    print("bmi",    bmi, "You are overweight")
else:
    print("bmi", bmi, "You are obese")