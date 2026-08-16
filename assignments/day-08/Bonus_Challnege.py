'''
Author : Akash pawar
Sprint -08
Bonus challenge
desc:find the emp with highets salary among dictioary items'''
employees = [
    {"name": "Akash", "salary": 50000},
    {"name": "Rahul", "salary": 70000},
    {"name": "Priya", "salary": 60000}
]

max=0
for emp in employees:
   #max=emp["salary"]
   if(max<emp["salary"]):
      max=emp["salary"]

print(max)

for emp in employees:
   if(emp["salary"]==max):
      print(emp)
