'''
Author : Akash Pawar
Sprint:07
Assignment:Shopping cart
desc:Lists operation perform

'''
cart=[]
for i in range(5) :
    cart.append(input(f"Enter {i+1}th item  "))

for items in cart :
    print("Cart items :",items)    