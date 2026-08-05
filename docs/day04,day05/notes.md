What is a loop?
 Loop is the repeatative function 

for
  we can use this when we have knowledge abot how many times we need to repeat the task
while
  while loop used when we dont know actual iteration
range()
   range is the function which can tell how many times,within range,and steps also for iteration

   for i in range(5)  #01234
   for i in range(1,5)  # 1234
   for in range(1,10,2) #13579 
break
  we use this statment for end the loop

  for i in range(1,5)
  if i==3:
   break    # 1 2 
  print(i)
continue
  this statement can pass particular action in the loop

for i in range(1,5)
  if i==3:
   continue     # 1 2 4
  print(i) 

Infinite loops
   when there is no case where the loop stops then it becomes infinite
  
  while True:
   print("Hello")


Real-world use cases