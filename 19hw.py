

def menu():
    print("### Banking System ### ")
    print("1. Check balance\n2. Deposit money\n3. Withdraw\n4. exit")
    
balance = 0

while(True):
    menu()
    
    try:
        choice = int(input("Enter your choice"))
        
    except ValueError:
        print("Invalid input!Please enter a number from 1 to 4")
    
    if choice == 1:
        print("Current Balance is:", balance)
        
    elif choice == 2:
        
        try:
            amount = int(input("Enter amount to deposit: "))
            if amount<=0:
                print("enter positive amount")
            else:
                balance += amount
                print(f"{amount} depositted succesfully")
        except ValueError:
            print("Invalid number please enter positive number")
            
    elif choice ==3:
        try:
            amount = int(input("Enter amount to withdraw: "))
            if amount<=0:
                
                print("enter positive number")
                
            elif amount<=balance:
                balance -= amount
                print(f"{amount } withdrawn succesfully")

            else:
                print("withdraw not possible")
        except ValueError:
            print("Please enter valid number ")
            
    elif choice == 4:
        print("thank you using Banking system")
        break
    else:
        print("Invalid choice, please select valid option 1 to 4")