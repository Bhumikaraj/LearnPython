
#Write a program to check if someone is eligible for a bus pass. If they are below 5 years, the bus pass is free. If they are 60 years or older, they get a senior citizen discount. Otherwise, they pay the full price.

age=int(input("enter the age: "))

if age <= 5:
    print("Free")
elif age >= 60:
    print("senior discount")
else:
    print("pay full price")
    
    

#Create a program that checks the time of day (24-hour format) and prints whether it's time for breakfast, lunch, or dinner.
#Breakfast: 8 AM
#Lunch: 1 PM
#Dinner: 8 PM
#If none of these times, print "It's not meal time."  


time = int(input("enter the time: "))
if time == 8:
    print("breakfast time")
elif time == 13:
    print("lunch time")
elif time == 20:
    print("dinner")    
else:
    print("its not meal time")


#Write a program that checks whether a person is eligible for a library membership. If they are under 18, they get a student membership. If they are 60 or older, they get a senior citizen membership. Otherwise, they get a regular membership.

age1 = int(input("enter the age: "))

if age1 <= 18:
    print("student membership")
elif age1 >= 60:
    print("senior mmebership")
else:
    print("regular membership")