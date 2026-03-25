#arithmetic operations

a = 10
b = 2
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b)
print(a%b)
print(a+b-b/a%b**a)


x = 10
y = 20
print("before swapping x=", x, "and y=", y)
#swap the variables using a third variable
temp = x
x = y
y = temp
print("after swapping x=",x,"and y=",y)



m = 3
n = 5
print("before swapping m=", m, "and n =", n)
#swap the variables without using a third variable
m, n = n, m
print("after swapping m=", m, "and n =", n)