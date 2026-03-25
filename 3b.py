#repitition
greet = "hi! "*3
print(greet)


#concatenation
first_name = input("Enter fname: ")
last_name = input("Enter lname: ")
full_name = first_name + " " +last_name
print(full_name)


message = "Warning! "

print(message.upper()*2)
print(message.lower()*2)
print(message.strip()*2)
print(message.replace("Warning", "Error"))


print(len(message))  #length of the message
print(message[2])
print(message[2:4])
print(message[2:])
print(message[:3])
print(message[::2])


r = '''i miss
you papa'''
print(r)

s = "bhumika is \n a good girl"
z = "bhumika is \t a good girl"

print(s)
print(z)