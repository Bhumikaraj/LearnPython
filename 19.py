#menu driven programs


def addition(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b):
    return a/b

def menu():
    print("### SIMPLE CALCULATOR###")
    print("1. Add\n2. Subtract\n3. Multiply\n4. Division\n5. Exit")
    
while(True):
    menu()
    choice = int(input("Enter your choice: "))
    
    if choice in {1,2,3,4}:
        a = int(input("enter value of a: "))
        b = int(input("enter value of b: "))


    if choice == 1:
        print("Results: ", addition(a,b))
        
    elif choice == 2:
        print("Results: ", subtract(a,b))
        
    elif choice == 3:
        print("Results: ", multiplication(a,b))
        
    elif choice == 4:
        if b==0:
            print("division by zero is not possible")
            
        else:
            print("Results: ", division(a,b))

    elif choice == 5:
        print("quiting")
        break
        
    else:
        print("Invalid choice. Try again")
        