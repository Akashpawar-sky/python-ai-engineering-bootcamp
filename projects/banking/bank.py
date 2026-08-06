
def deposit(balance, amount):
  return balance+amount 

def withdraw(balance, amount):
  if balance<amount :
    return 'insufficient balance'
  else :
    return balance - amount


def check_balance(balance):
    return balance