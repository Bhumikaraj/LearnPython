#match case

num = int(input("enter Num: "))

match num:
    case 1:
        print("one")
    case 2:
        print("two")
    case 3:
        print("three")
    case 4:
        print("four")
    case _:
        print("some other number")
        

day = "Sunday"
match day:
    case "Monday"|"Tuesday"|"Wednesday"|"Thursday"|"Friday":
        print("its weekday")
        
    case "Saturday"|"Sunday":
        print("Its weekend")