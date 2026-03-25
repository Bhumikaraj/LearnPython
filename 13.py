#https://github.com/chandansgowda/learn-python-in-kannada/blob/main/notes/13.md

def add(*num):
    return sum(num)  

print(add(1,100,1))

#Using *args
def total_sum(*numbers):
    result = 0
    for num in numbers:
        result += num
    return result

print(total_sum(1, 2, 3, 4))



#Using **kwargs
def student_info(**details):
    #print(type(details))
    for key, value in details.items():
        print(f"{key}: {value}")

student_info(name="Anand", age=22, course="Python")
student_info(name="Bhumi", age=52)


#suppose we just have one line in a function we can use lamda funxtion to write that
#syntax----->lambda arguments: expression

""" def add(a,b):
    return a+b
 """
 #how to write this in lamda
 
 
add = lambda a,b : a+b
print(add(1,2))

double = lambda x : 2*x
print(double(200))


#list of students dict

students = [
    {"name":"bhumi","marks":10},
    {"name":"hamsika","marks":100},
    {"name":"latha","marks":90}
]
students.sort(key = lambda x: x["marks"], reverse = True)
print(students)


#recursion
def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(2))

#Nested function in Python
def outer_function(name):
    def inner_function():
        print(f"Hello, {name}!")
    inner_function()

outer_function("Anand")


def calculator(a,b):
    def add():
        print (a+b)
    def sub():
        print (a-b)
    def mult():
        print (a*b)
    add()
    sub()
    mult()
    
(calculator(1,15))
            