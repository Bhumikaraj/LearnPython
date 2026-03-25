class Mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
    
    def phone(self):
        print(f"Brand : {self.brand}, Price: {self.price} $")
        
mobile1 = Mobile("Apple", 25000)
mobile2 = Mobile("Oppo",10000)

mobile1.phone()
mobile2.phone()



class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        
    def display_info(self):
        print(f"{self.name} scored {self.marks}")

student1 = student("Bhumika", 100)
student2 = student("Ankith", 10)
    
    
student1.display_info()
student2.display_info()