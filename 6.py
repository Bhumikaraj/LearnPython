#https://github.com/chandansgowda/learn-python-in-kannada/blob/main/notes/6.md

my_tuple = ("apple", "banana", "cherry")
numbers_tuple = (1, 2, 3, 4)
print(my_tuple.count(1))
my_tuple = ("apple", "banana", "cherry")
print(my_tuple.index("banana"))  # Output: 1


#set
my_set = {10,200,4}
print(my_set)

s1 = {1,2,3}
s2 = {3,4,5}
print(s1 | s2)
print(s1 & s2)
print(s1 - s2)
print(s1 ^ s2)

s1.add(6)
print(s1)
s1.remove(3)
print(s1)
s1.discard(6)
s1.pop()