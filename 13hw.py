#Lambda Function: Write a lambda function that multiplies two numbers.
mult = lambda a,b : a*b
print(mult(2,2))


#Recursive Function: Write a recursive function that calculates the sum of the first n numbers.
def add(num):
    if num <=0:
        return 0
    else:
        return num + add(num-1)
print((add(4)))


#Variable-Length Arguments: Write a function that accepts any number of arguments and returns their average.
def avg(*num):
    if len(num)==0:
        return 0
    return sum(num) / len(num) 
print(avg(4,10,9))