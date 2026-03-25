#if-elif-else

x = int(input("enter the number to check if its even or odd: "))
if x%2==0:
    print("Even")#indentation
    
else:
    print("Odd")



signal = input("whats the colour of the signal: ")
if signal == "red":
    print("stop")
    
elif signal =="yellow":
    print("get ready")
    
else:
    print("go")
    
    
    
day = input("enter the day: ")

match day:
    case "Monday":
        print("Start of the work week.")
    case "Friday":
        print("Almost weekend!")
    case "Saturday" | "Sunday":
        print("It's the weekend!")
    case _:
        print("Just another weekday.")
        
        
time = int(input("enter time: ") )

if time == 8:
    print("It's breakfast time!")
elif time == 13:
    print("It's lunch time!")
elif time == 20:
    print("It's dinner time!")
else:
    print("It's not a meal time.")