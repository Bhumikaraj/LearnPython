#Write a program that counts from 1 to 10 using a while loop.

i = 1
while i<=10:
    print(i)
    i = i + 1


#Create a program that prints all odd numbers between 1 and 20 using a while loop.
i = 1
while i<20:
    if i%2 != 0:
        print("printing all odd numbers: ",i)
    i = i + 1
  
#Write a program that simulates a bus ticket booking system. The bus has 8 seats. Each time a seat is booked, the available seats decrease. When there are no seats left, the loop stops and displays a message saying "All seats are booked."
  
seats = 4
while seats>0:
    print(f"{seats} are avaialble")
    booking = input("do you want to book? (yes/no): ").lower()
    if booking == "yes":
        print("Booking done")
        seats = seats - 1
    else:
        print("booking not done")
        
print("All seats booked!")


#Write a program that counts down from 10 to 1 using a while loop and prints "Happy New Year!" after the countdown is over.

timer = 10

while timer>0:
    
    print(timer)
    timer = timer - 1
print("Happy new year!!")

#ATMPin

pin = "1234"
trails = 1

while trails<=3:
    user_pin = input(f"trail number {trails} | Enter the pin: ")
    trails += 1
    if user_pin == pin:
        print("Correct")
    else:
        print("Incorrect")
        