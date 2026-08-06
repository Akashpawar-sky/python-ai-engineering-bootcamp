'''
Author : Akash Pawar
Sprint:06
topic : function
Bonus challenge :temperature converter

'''
def celcius_to_fahrenheit(tempC) :
    return (tempC*1.8)+32

def fahrenheit_to_celcius(tempF) :
    return (tempF-32)/1.8


print("80F into Celcius =",fahrenheit_to_celcius(80))
print("0C into Fahrenheit =",celcius_to_fahrenheit(0))