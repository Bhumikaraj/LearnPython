#https://github.com/chandansgowda/learn-python-in-kannada/blob/main/notes/16.md
class Movie:
    def __init__(self, title, rating):
        self.title = title
        self.rating = rating
        
    def display(self):
        print(f"{self.title} movie has {self.rating} star rating")
        
m1 = Movie("Mungaru Male", 5)
m1.display()



class Employee:
    def __init__(self, name, designation, salary = 30000):
        self.name = name
        self.designation = designation
        self.salary = salary
        
    def dis_emp_details(self):
        print(f"Name: {self.name} , Designation : {self.designation}, Salary: {self.salary}")
        
        
e1 = Employee("Bhumika","software engineer", 500000)
e2 = Employee("Ankith", "SCM", )
e3 = Employee("Ammu", "python coder", 20000)
        
e1.dis_emp_details()
e2.dis_emp_details()
e3.dis_emp_details()