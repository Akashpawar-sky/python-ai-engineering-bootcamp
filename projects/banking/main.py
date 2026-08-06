'''
Author=Akash Pawar
Sprint-06
Mini Project:Banking Utility Library
Desc: Create functions  for mathematical operations
'''
from banking.bank import check_balance, deposit, withdraw


balance = 100000
while True:
    choice = int(input("Enter Your Choice of operation number \n1. Deposit \n2. Withdraw \n3. Check Balance\n4. Exit\n"))
    if choice == 1:
        amount = int(input("Enter amount to deposit: "))
        balance = deposit(balance, amount) # type: ignore
        print("New Balance", balance)
    elif choice == 2:
        amount2 = int(input("Enter amount to Withdraw: "))
        balance = withdraw(balance, amount2) # type: ignore
        print("New Balance", balance)
    elif choice == 3:
        print(check_balance(balance)) # type: ignore
    elif choice == 4:
        print("Exiting")
        break
    else:
        print("Invalid choice. Please try again.")
  