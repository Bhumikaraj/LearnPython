#que1
a = int(input("Enter num 1: "))
b = int(input("Enter num 2: "))
print(a>10 and b>10)
print(a<2 or b<5)
print(not(a < b))


#ques2
age = int(input("enter age: "))
if age >= 18:
    print("you are an adult ")
else:
    print("you are a minor")

#ques3
name = input("enter name : ")
print("a" in name)
print("python" not in name)


#ques4
x = 2
y = 4

print(x&y)
print(x|y)
print(x^y)
print(x<<2)
print(y>>1)