#file handling

#read write create


file = open("notes.txt", "r")
contents = file.readlines() #readlines gives us in list form  #readline give just first line  #read gives all content of the file
print(contents)
file.close()


file1 = open("student.txt", "w")

print(file1.write("bhumika"))
file1.close()


#instead of writting open close everytime, we can use "with"
#automatically closes the file
#with open("class.txt", "w") as file:



#homework
#1
friends = []
for i in range(3):
    name = input(f"Enter name of friend {i+1}: ")
    friends.append(name)

# Write them into friends.txt, one per line
with open("friends.txt", "w") as f:
    for friend in friends:
        f.write(friend + "\n")

print("Friends written to friends.txt successfully!\n")


#2
student_name = input("Enter student name: ")
marks = input("Enter marks: ")

# Append to marks.txt in format: Ravi - 85
with open("marks.txt", "a") as f:
    f.write(f"{student_name} - {marks}\n")

print("Student marks appended to marks.txt successfully!\n")



#3
filename = input("Enter filename to count lines (e.g., friends.txt): ")

try:
    with open(filename, "r") as f:
        lines = f.readlines()
        print(f"The file '{filename}' has {len(lines)} lines.\n")
except FileNotFoundError:
    print(f"File '{filename}' not found.\n")


#4
search_name = input("Enter a name to search in friends.txt: ")

found = False
try:
    with open("friends.txt", "r") as f:
        for line in f:
            if search_name.strip().lower() == line.strip().lower():
                found = True
                break

    if found:
        print("Found!")
    else:
        print("Not Found!")
except FileNotFoundError:
    print("friends.txt file not found.")


