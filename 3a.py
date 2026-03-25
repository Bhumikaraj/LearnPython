

boy_name = input("Enter boy name: ")
boy_age = int(input("enter age: "))
girl_name = input("Enter girl name: ")
girl_age = int(input("enter age: "))
age_diff = abs(boy_age - girl_age)
print("Their age difference is : ", age_diff)
print(boy_name +  " loves " + girl_name)

#formatted strings--codes look more cleaner
print(f"{boy_name} loves {girl_name}. Their age diff is {age_diff}")

