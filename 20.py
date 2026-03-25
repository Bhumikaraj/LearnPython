class Account:
    def __init__(self, id, holder_name):
        
        self.id = id
        self.holder_name = holder_name
        self._balance = 0 #protected(encapsulation)
        
    def check_balance(self):
        print(f"Balance: {self._balance}")
        
    def deposit(self, amount):
        if amount <= 0:
            print("enter positive amount")
        else:
            self._balance += amount
            print(f"Amount deposited. Updated balance is : {self._balance} ")
    
    def withdraw(self, amount):
        if self._balance >= amount:
            self._balance -= amount
            print(f"Amount is withdrawn. Updated balance is : {self._balance}")
        else:
            print("balance is low ")
            

class SavingsAccount(Account):#inheritence
    
    def calculate_interest(self):
        INTEREST_RATE = 0.04 #4%
        interest = self._balance * INTEREST_RATE
        print(f"Interest: {interest}")
        

class CurrentAccount(Account):
    def withdraw(self, amount): #polymorphism
        overdraft_limit = 1000
        if self._balance + overdraft_limit >= amount:
            self._balance -= amount
            print(f"Amount is withdrawn. Updated balance is : {self._balance}")
        else:
            print("balanced asked is over limit ")

class Bank:
    def __init__(self, name, city):
        self.name = name
        self.city = city
        self.__accounts = {}
        
    def create_account(self, id, holder_name, type):
        if type == "savings":
            new_account = SavingsAccount(id,holder_name)
        elif type =="current":
            new_account = CurrentAccount(id,holder_name)
            
        self.__accounts[id]= new_account
        print("Account is created")
        return new_account
    
    def get_account(self, id):
        if id not in self.__accounts:
            print("Acc not found")
            return None
            
        else:
            account = self.__accounts[id]
            print(f"\nID: {account.id}\nHolder Name: {account.holder_name}")
            return account

bob = Bank("Bank of baroda", "yeshwanthpur")
s1= bob.create_account("1","bhumika","savings")
c1 = bob.create_account("1","Virat","current")

s1.deposit(1000)
c1.deposit(10)

s1.withdraw(2000)
c1.withdraw(20)

s1. calculate_interest()