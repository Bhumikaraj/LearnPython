#question1

tup = (1,2,3,4,5)
#cant modify or add so this is not possible tup.add(6)


print(tup[1:3]) #Perform slicing on the tuple to extract the second and third elements.
tup1 = (1,2,3,4,5)
tup2 = (10,20,30,40,50)

print(tup1 + tup2) #Concatenate the tuple with another tuple.


#question2
#Create two sets: one with your favorite fruits and another with your friend’s favorite fruits.
s1 = {"apple", "banana"}
s2 = {"banana", "mango"}

print(s1 | s2)
print(s1 & s2)
print(s1 - s2)

#Add a new fruit to your set.
s1.add("papaya")
print(s1)

#Remove a fruit from your set using both remove() and discard(). What happens when the fruit doesn’t exist?

s2.discard("papaya")
print(s2)

#s2.remove("papaya")#this will throw error
s2.remove("mango")
print(s2)



#question3
#Create a list of elements and convert it into both a tuple and a set.
list1 = [1,2,3,4]
print(type(list1))
print(list1)

tup = tuple(list1)
set1 = set(list1)

#Print both the tuple and the set.
print(type(tup))
print(tup)

print(type(set1))
print(set1)

#Try to add new elements to the tuple and set. What differences do you observe?

#tup.add(5)  #not able to change becaue its not modifiable
#print(tup)

set1.add(5)
print("after adding a new element in set: ",set1)

