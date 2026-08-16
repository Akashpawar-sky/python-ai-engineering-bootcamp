Dictionary:
   stores elemnts in key :value pair
   # A dictionary is a mutable collection that stores data as key-value pairs.
Key
  key always unique used to search/update value 
Value

  value may be duplicate or might be any type like int ,float ,string
  
  # employee.get("salary", 0)

→ 0

This is particularly useful when dealing with incomplete external data.

get()
    we can find the value by their key
keys()
    we can print all the keys present in the dictionary
values()
    we can see all the values using this method
items()
   we can see every pair usibg this operations

Nested dictionary
   dictioary within dictionary
      employee={ "name":"Akash",

      "contact":  {"phone":8907,"city":"Nagpur"},
      "salary":1600
      }

# access
 employee["contact"]["city"]

List of dictionaries
   we acn write multiple dictioray as element in list
   employees=[{"name":"aksh},
               {"name":"vikas"}      ]
Set
   # sets are used to store unique values
   # Sets are unordered collection
  
Union
   we can combine unique elements from multiple sets using this set1 | set2
Intersection
   we can get intersecting elements from multiple sets  using this set1 & set2
Difference
  we can find the difference between two sets using thsi   set1-set2



  When would you use each?
List → when data might change
Tuple →when data not changeable or mutable
Dictionary → Use a dictionary when your data has named attributes / key-value relationships.
Set →  Unique elements


For dictionaries:

employee.pop("salary")

removes the item associated with the "salary" key.

# Dictionaries don't have the list-style:

# list.remove()

So remember: