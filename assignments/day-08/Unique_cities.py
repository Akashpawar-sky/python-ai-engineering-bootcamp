'''
Author:Akash pawar
Sprint =08
Assignment :Unique cities
Desc: Set usses

'''

from enum import unique


cities = [
    "Nagpur",
    "Pune",
    "Nagpur",
    "Mumbai",
    "Pune",
    "Delhi"
]

unique_cities=set(cities) # List to Set conversion

for city in unique_cities :
    print(city)


print(unique_cities)