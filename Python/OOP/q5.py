class BankAccount:
  def __init__(self, balance):
    self.__balance = balance

  def show_history(self):
    return "Loged transaction"
  
  def deposit(self, amount):
    if amount > 0:
     self.__balance +=amount
     return self.show_history()
    
  def withdraw(self, amount):
    if amount > self.__balance:
      return "Insufficient amount"
    else:
      self.__balance -=amount
      return self.show_history()
    

  def get_balance(self):
    return self.__balance

balance = BankAccount(1000) 
print(balance.get_balance())
print(balance.deposit(500))
print(balance.withdraw(200))

      
    