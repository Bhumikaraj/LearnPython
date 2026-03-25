class Student:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age  # Private attribute

    # Getter for age
    def get_age(self):
        return self.__age
    
    def get_name(self):
        return self.__name 
    
    #setter for name
    def set_name(self, name):
         self.__name = name
    
    # Setter for age
    def set_age(self, age):
        if age > 0:  # Validation
            self.__age = age
        else:
            print("Invalid age")

# Usage
s = Student("Anita", 20)
print(f"Name: {s.get_name()} , Age: {s.get_age()}")  # Accessing age with getter
s.set_age(21)  # Modifying age with setter
s.set_name("Anitha dongre")
print(f"Updated Name: {s.get_name()}, Updated Age: {s.get_age()}")


#overloading
class MathOperations:
    def add(self, a, b, c=0):
        return a + b + c  # Handles both 2 and 3 parameter cases

# Usage
math = MathOperations()
print(math.add(5, 10))     # Two arguments
print(math.add(5, 10, 15)) # Three arguments

#overridding

class Animal:
    def sound(self):
        print("This animal makes a sound")

class Dog(Animal):
    def sound(self):
        super().sound()
        print("Dog barks")  # Overrides the parent class method

# Usage

dog = Dog()
dog.sound()  # Calls the overridden method in Dog class



from abc import ABC, abstractmethod

class Vehicle(ABC):  # Abstract base class
    @abstractmethod
    def start_engine(self):
        pass  # Abstract method with no implementation

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started")

# Usage
car = Car()
car.start_engine()