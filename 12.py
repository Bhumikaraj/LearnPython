#functions
#example1
def marraiage(boy, girl):
    print(f"{boy} is groom")
    print(f"{girl} is bride")
    print(f"{boy} and {girl} are married")
    
marraiage("Chandan","chanadana")#positional arguments
marraiage("Ankith","Bhumika")
marraiage(boy="mahesh",girl="monu")#keyword arguments




#example 2
def tables(num):
    for i in range(1,11):
        print(f"{num}x{i}={num*i}")
tables(5)
tables(15)
tables(55)


#example3
def func(num):
    return int(str(num)*3)

a = 100
b = func(1)
c = a + b
print(c)


def add(a,b):
    return a+b
result=add(3,4)
print(result)


queen = "bhumika"#global variable

def student():
    king = "alex"#local variable
    print(king)
    
student()# Prints local variable
print(queen)# Prints global variable
