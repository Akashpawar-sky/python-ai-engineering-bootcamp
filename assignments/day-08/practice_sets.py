# sets are used to store unique values

num={1,2,2,3,4,4,5,0}
print(num) #Remove dups and soretd also

cities = [
    "Nagpur",
    "Pune",
    "Nagpur",
    "Mumbai",
    "Pune"
]

unique_cities=set(cities)   #CONVERSTED LIST INTO SET
print(unique_cities)

#Set ops
python_students = {"Akash", "Rahul", "Priya"}

java_students = {"Rahul", "Amit", "Priya"}

print("Unioin of sets")

print(python_students | java_students)  #Unioin of two sets

print("Intersection ")
print(python_students & java_students)

print("Difference")
print(python_students - java_students)