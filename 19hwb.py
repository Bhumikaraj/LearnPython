def menu():
    print("### GROCERY STORE###")
    print("1. Add item\n2. remove item\n3. View total\n4. Exit")
    
store_items = {
    "apple":30,
    "banana": 35,
    "kiwi":40,
    "mango":100
}

def add_item():
    print("Available items are: ")
    for item, price in store_items.items():
        print(f"- {item.capitalize()} ({price})")
    item = input("enter the name to add: ").lower()
    
    if item in store_items:
        qty = int(input(f"How many {item}s? "))
        if qty <= 0:
            print(" Quantity must be more than 0.")
        else:
            cart[item] = cart.get(item, 0) + qty
            print(f" Added {qty} {item}(s) to your cart.")
    else:
        print(" Item not found in store.")
    
    
def remove_item():
    if not cart:
        print("🛒 Your cart is empty.")
        return

    print("\nItems in your cart:")
    for item, qty in cart.items():
        print(f"- {item.capitalize()} (x{qty})")

    item = input("Enter item name to remove: ").lower()
    if item in cart:
        qty = int(input(f"How many {item}s to remove? "))
        if qty <= 0:
            print(" Quantity must be more than 0.")
        elif qty >= cart[item]:
            del cart[item]
            print(f" Removed all {item}(s) from your cart.")
        else:
            cart[item] -= qty
            print(f" Removed {qty} {item}(s) from your cart.")
    else:
        print(" Item not found in your cart.")

def view_total():
    if not cart:
        print(" Your cart is empty.")
        return

    total = 0
    print("\n Cart Summary:")
    for item, qty in cart.items():
        price = store_items[item]
        subtotal = price * qty
        total += subtotal
        print(f"- {item.capitalize()} x{qty} = ₹{subtotal}")
    print(f"\n Total Price: ₹{total}")
   
cart = {}

while(True):
    menu()
    
    try:
        choice = int(input("Enter your choice:"))
        
    except ValueError:
        print("Enter valid number from 1 to 4")
        
    if choice == 1:
        add_item()
        
    elif choice == 2:
        remove_item()
        
    elif choice == 3:
        view_total()
        
    elif choice ==4:
        print("Exiting")
        break
    else:
        print("Invalid choice. Please try again")  