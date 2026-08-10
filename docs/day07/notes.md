Lists:
  A list is an ordered, mutable collection that allows us to store multiple values in a single variable.

  # elemnets can be different types 




Tuples
  Tuples is same as lists but different is lists can change but tuple not because of
   # immutablity

Indexing
  Python provide index for 
  # It's for accessing an element at a particular position.index always start from 0
  like :
  studenst=['aman','ajay','arun']
  stuedents[0] ---> aman
Negative Indexing
  it is the opposite of index negative indexing start from last of lisst or tuples 
  like:
  studenst=['aman','ajay','arun']
  stuedents[-1]---> arun
Slicing
  Slicing  is done when we need particular range elemnts from lists or tuples like
   studenst=['aman','ajay','arun','mira','navin']
   # stuedents[1,4] ---> ajay,arun,mira
  4 is excluded
append
 append operation add new element at end of the list
 studenst=['aman','ajay','arun']
  stuedents.append("Laksh")>>>
  studenst=['aman','ajay','arun','Laksh']
insert
 insert operation will insert element at specific position which we provide
 studenst=['aman','ajay','arun']
 students.insert(2,"meera")
 studenst=['aman','meera','ajay','arun']
remove
  will remove provided elemnet from lists
  studenst=['aman','ajay','arun']
  students.remove("ajay")
  studenst=['aman','arun']
pop
 pop operation will remove last element from lists
 studenst=['aman','ajay','arun']
 students.pop()
 studenst=['aman','ajay']

 # But pop() can also take an index:

students.pop(1)

So remember:

remove(value)
pop(index)

len
will return length of lists or tuples
studenst=['aman','ajay','arun']
len(studens)
3
Looping through lists
we can loop lists by using index number
 studenst=['aman','ajay','arun']
 
 for student in students :
  print(student)