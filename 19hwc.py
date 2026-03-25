
students = []
def add_details():
    name = input("enter the name: ")
    age = input("enter the age: ")
    grade = input("enter grade: ")
    
    student ={
    "name": name,
    "age": age,
    "grade": grade
    }
    students.append(student)
    print("Students succefully added!")
    
    
def display_details():
    if not students:
        print("student is not available")
    else:
        print("Displaying student info:")
        for idx, student in enumerate(students, start =1):
            print(f"Student {idx}:")
            print(f"  Name : {student['name']}")
            print(f"  Age  : {student['age']}")
            print(f"  Grade: {student['grade']}")
        print()

def menu():
    print("###Student details###")
    print("1. Add student details\n2. Display student details\n3. exit")
    
while(True):
    menu()
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        add_details()
    
    elif choice == 2 :
        display_details()
        
    elif choice ==3:
        print("exiting bye")
        break
    else:
        print("Invalid choice try again")