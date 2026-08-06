'''
Author=Akash Pawar
Sprint-06
Mini Project:Banking Utility Library
Desc: Bank utility opereations using multifile functions   
hard to me beacause dont know exception and main function and imports also
'''
from bank import check_balance, deposit, withdraw


def main():
    balance = 100000
    while True:
        try:
            choice = int(
                input(
                    "Enter Your Choice of operation number \n1. Deposit \n2. Withdraw \n3. Check Balance\n4. Exit\n"
                )
            )
        except ValueError:
            print("Please enter a valid number for the choice.")
            continue

        if choice == 1:
            try:
                amount = int(input("Enter amount to deposit: "))
            except ValueError:
                print("Please enter a valid integer amount.")
                continue
            balance = deposit(balance, amount)
            print("New Balance", balance)
        elif choice == 2:
            try:
                amount2 = int(input("Enter amount to Withdraw: "))
            except ValueError:
                print("Please enter a valid integer amount.")
                continue
            result = withdraw(balance, amount2)
            if isinstance(result, str):
                print(result)
            else:
                balance = result
                print("New Balance", balance)
        elif choice == 3:
            print(check_balance(balance))
        elif choice == 4:
            print("Exiting")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()


