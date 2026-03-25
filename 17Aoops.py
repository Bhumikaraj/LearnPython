# class Database:
#     def __init__(self):
#         self.storage = {} #public
#         self._storage = {} #protected
#         self.__storage = {} #private can be accessed only by the methods of that class

#Encapsulation
class ATM:
    def __init__(self, balance):
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited {amount}. New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Insufficient balance")

atm = ATM(1000)
atm.deposit(500)
atm.withdraw(300)


class User:
    def __init__(self, username, password):
        self.username = username
        self.__password = password  # Private attribute

    def get_username(self):
        return self.username

    def check_password(self, password):
        return password == self.__password

user = User("dev_karnataka", "pass1234")
print(user.get_username())  # Access allowed
print(user.check_password("wrong_pass"))  # Returns False
print(user.check_password("pass1234"))  # Returns True



class Database:
    def __init__(self):
        self.__storage = {}

    def save_data(self, key, value):
        self.__storage[key] = value
        print(f"Data saved for {key}")

    def get_data(self, key):
        return self.__storage.get(key, "No data found")

db = Database()
db.save_data("user_101", {"name": "Raj", "age": 30})
print(db.get_data("user_101"))









#HW
class BankAccount:
    def __init__(self, account_number, balance):
        self.__account_number = account_number
        self.__balance = balance
        
    def check_balance(self):
        print(f"Account number : {self.__account_number}  balance is : {self.__balance}")
        
    def deposit(self, amount):
        self.__balance += amount
        print(f"Account number : {self.__account_number} has Deposited amount {amount}. New balance: {self.__balance}")
        
    def withdraw(self, amount):
        if amount <= self.__balance:     
            self.__balance -= amount
            print(f"Account number : {self.__account_number} Withdrew {amount}. New balance : {self.__balance}")
        else:
            print("Insuffiecient funds")
            
            
acc1 = BankAccount(1001, 5)
acc1.check_balance()
acc1.deposit(5)
acc1.withdraw(4)

class phone:
    def __init__(self):
        pass
    def call_contact(self):
        pass
    
    def take_picture(self):
        pass
    