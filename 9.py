i = 1
while i <= 5:
    print(i)
    i = i + 1
    
sheep_count = 1
while sheep_count <= 5:
    if sheep_count == 4:
        sheep_count += 1
        continue
    print(f"Sheep {sheep_count}")
    sheep_count += 1

  
pin = ""
correct_pin = "123"
    
while pin != correct_pin:
    pin = input("enter the pin: ")
    if pin != correct_pin:
        print("Incorrect pin. try again")
print("Pin accepted")



available_seats = 5

while available_seats > 0:
    print(f"the available seats are: {available_seats}")
    booking = input("do you want to book seat? (yes / no): "). lower()
    
        
    if booking == "yes":
        available_seats = available_seats - 1
        print("seat booked")
        
    else:
        print("no booking made")
print("all seats booked")


snacks_available = 3
money = 10

while snacks_available > 0 and money > 0:
    print(f"Snacks available: {snacks_available}. Money: ₹{money}")
    buy = input("Do you want to buy a snack for ₹5? (yes/no): ").lower()
    
    if buy == "yes" and money >= 5:
        snacks_available -= 1
        money -= 5
        print("Snack purchased!")
    else:
        print("No purchase made.")
        
print("Either snacks are sold out or you are out of money.")