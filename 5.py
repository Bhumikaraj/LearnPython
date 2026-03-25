#lists

items = ["bru","coffee","milk","honey","bru2"]
print(items)
print(items[-1])
print(items[2])

items.pop() #this will remove last entered list element
items.pop(0) #this will remove first entered list element
items.append("biscuit")#adds this element to the end of list
items.insert(1,"maggie") #adds the element to the desired position in the list

items.remove("coffee")
print(items)


fruits = ["apple","banana","cherry"]
print(fruits)
fruits[1] = "mango"
print(fruits)

fruits.clear()#clears the list
print(fruits)


#nestedlist

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Accessing elements in a nested list
print(matrix[0])  # Output: [1, 2, 3] (first row)
print(matrix[1][1])  # Output: 5 (element in the second row, second column)