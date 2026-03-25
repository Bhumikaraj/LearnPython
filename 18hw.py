class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
        
        
    def get_balance(self):
        return self.__balance
    
    def update_balance(self, amount):
        if amount>=0:
            self.__balance = amount
        else:
            print("Balance cant be negative")
            
            
acc = BankAccount(1000)
print(f"Initail balance: {acc.get_balance()}")
acc.update_balance(50)
print(f"Updated balance: {acc.get_balance()}")
acc.update_balance(-50)
print(f"Updated balance: {acc.get_balance()}")


class calculator:
    def multiply(self, a ,b, c=1):
        return a*b*c
    
cal = calculator()

print(cal.multiply(2,2))

class Shape:
    def draw(self):
        print("Drawing shape")
        
class Circle(Shape):
    def draw(self):
        super().draw()
        print("Drawing circle")
    
c = Circle()
c.draw()


from abc import ABC, abstractmethod

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
    
    
class Manager(Employee):
    def __init__(self, hours, rate):
        self.hours = hours
        self.rate = rate
        
    def calculate_salary(self):
        return self.hours*self.rate
    
emp1 = Manager(10,10)
print(emp1.calculate_salary())
        
    