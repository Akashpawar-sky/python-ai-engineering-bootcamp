'''
Author: Akash pawar
Sprint:4
MiniProject: ATM withdrawal

'''
Current_balance=int(input("Enter your current balance: "))
withdrawal_amount=int(input("Enter the amount you want to withdraw: "))

if withdrawal_amount>Current_balance:
    print("Insufficient balance")
else:
    Current_balance=Current_balance-withdrawal_amount
    print("Withdrawal successful")
    print("Your current balance is: ", Current_balance)