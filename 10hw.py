#Write a for loop that prints all multiples of 3 between 1 and 30.

for i in range(1,31):
    if i%3==0:
        print(i, end=" ")
print()

#Write a program using a for loop that calculates the sum of numbers from 1 to 10.

sum = 0
for j in range(1,11):
    sum += j
print(sum)

#Print Your Name Letter by Letter:
#Write a program that takes your name as input and prints each letter of your name using a for loop.

name = input("enter name: ")
for letter in name:
    print(letter)

#Count Vowels in a String:
#Write a program that counts how many vowels are in a given string using a for loop.

vowel = "aeiouAEIOU"
text = input("enter a text: ")
count = 0

for char in text:
    if char in vowel:
        count +=1
print("number of vowls are : ", count)
        
  