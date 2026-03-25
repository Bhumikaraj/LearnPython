class Family:
    def __init__(self, surname):
        self.surname = surname
    
class Child(Family):
    def __init__(self, surname, name):
        super().__init__(surname)
        self.name = name

child1 = Child("Raj","Bhumika")
print(f"{child1.name} {child1.surname}")


class User:
    def __init__(self, username):
        self.username = username
    
    def login(self):
        print(f"{self.username} has logged in")

class Admin(User):
    def delete_user(self, user):
        print(f"Admin {self.username} has deleted user {user}")
        
admin = Admin("Raj fashions")
admin.login()
admin.delete_user('user12')


class Animal:
    def make_sound(self):
        print("Animal is making sound")
        
class Dog(Animal):
    def make_sound(self):
        print("Bark")
        
class Cat(Animal):
    def make_sound(self):
        print("Meow")
  
  
animals = [Dog(), Cat()]
for animal in animals:
    animal.make_sound()   
    
    
    
class Notification:
    def send(self):
        pass

class EmailNotification(Notification):
    def send(self):
        print("Sending Email")

class SMSNotification(Notification):
    def send(self):
        print("Sending SMS")

notifications = [EmailNotification(), SMSNotification()]
for notification in notifications:
    notification.send()
    
    
    
#HW
class Vehicle:
    def start(self):
        print(f"Vehicle has started")
        
        
class Bike(Vehicle):
    def __init__(self, name):
        self.name = name
    def ride(self):
        print("Ridding")

bike1 = Bike()
bike1.start()
bike1.ride()

class Shape:
    def calculate_area(self):
        print("Calculating Area")
        
        
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        
    def calculate_area(self):
        return 22/7 * self.radius ** 2
    

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
        
    def calculate_area(self):
        return self.length * self.width

shapes = [
    Circle(5),
    Rectangle(2,2),
    Circle(2),
    Rectangle(3,3)
]

for shape in shapes:
    area = shape.calculate_area()
    print(f"{type(shape).__name__} area: {area:.2f}")