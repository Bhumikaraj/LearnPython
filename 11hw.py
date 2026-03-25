#Create a list of Kannada foods. Use list comprehension to create a new list where each food name is in uppercase.
foods = ["shavige","roti","uppitu"]
upper_food = [food.upper() for food in foods]
print(upper_food)


#Create a dictionary of 5 items with their prices. Write a program that calculates the total price of all items using a for loop.
food_list = {"apple": 22,
          "banana": 23,
          "papaya": 25,
          "mango": 40,
          "strawberry": 60}
total = 0

for price in food_list.values():
    total = total + price
print(total)

#Create a list of numbers from 1 to 10. Use list comprehension to generate a list of their squares.

listofnum = [num for num in range(1,11)]
print(listofnum)

square = [num**2 for num in listofnum]
print(square)

#Create a list of 3 dictionaries, where each dictionary contains the name, age, and marks of a student. Loop through the list and print each student's information.
students = [{"name": "abhay","age":22, "marks": 106}, {"name":"swaroop","age":25,"marks": 200}, {"name":"shashi","age":55, "marks": 500}]
for student in students:
    print("name:", student["name"]) 
    print("Age:", student["age"])
    print("Marks:", student["marks"])
    print("---")

#Create a dictionary where the keys are Kannada cities, and the values are their populations. Use dictionary comprehension to filter out cities with populations below 10 lakhs.

cities = {"rajajinagr": 2,
          "malleshwaram": 25,
          "hebbal":60}

x = {key: value for key, value in cities.items() if value<10}
print(x)


#Prints the entire matrix row by row.
#Prints the sum of each row in the matrix.

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("matrix: ")
for row in matrix:
    print(row)
    
print("sum of rows: ")
for index,row in enumerate(matrix):
    row_sum = sum(row)
    print(f"Row {index+1} sum: {row_sum}")