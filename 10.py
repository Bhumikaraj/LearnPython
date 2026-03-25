bag = ("red","yellow","green")
for ball in bag:
    print(ball)

print(" ")
cities = ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru"]
for city in cities:
    print(city)

print(" ")


for i in range(1,11,2):
    print(i, end=" ")
print(" ")  



name = "bhumika"
for index,letter in enumerate(name):
    print(letter*(index+1))
print(" ")   
    

l = [1,22,445,876]
for index, num in enumerate(l):
    print(f"{num} is in {index}th index")
    
print(" ")

for i in range(1,6):
    for j in range(1,6):
        print(f"{i} x {j} = {i*j}")
    print()


cities = ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru"]
for city in cities:
    if city == "Hubballi":
        print(f"Found {city}!")
        break
    print(city)
print()


cities = ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru"]
for city in cities:
    if city == "Hubballi":
        continue
    print(city)
print()


    
cities1 = ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru"]
for index, city in enumerate(cities1):
    print(f"City {index + 1}: {city}")
    
laddus = 5
friends = ["Rahul", "Sneha", "Aman", "Priya"]

for friend in friends:
    if laddus > 0:
        print(f"{friend} gets a laddu!")
        laddus -= 1
    else:
        print("No laddus left!")
print()       
        
d = {"name": "bhumika",
     "age": 22,
     "income": 100}

#print(d.items())
for key, value in d.items():
    print(key, "", value)