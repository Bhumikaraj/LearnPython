#map,filter,reduce

nums = [1,2,3,4,5]
res = []

def double(x):
    return x*2

res = map(double, nums)
print(list(res))


#or
#nums = [1,2,3,4,5]
#res = map(lambda x: x*2, nums)
#print(list(res))
#--------------------------------------------------------------------------------------------
a = [1,2,3]
b = [4,5,6]
res = []

for i in range(len(a)): 
    res.append(a[i]+b[i])
print(res)


#Or
#a = [1,2,3]
#b = [4,5,6]
#res = map(lambda x,y: x+y,a,b)
#print(list(result))
#---------------------------------------------------------

list1 = [1,2,3,4,5]
def is_odd(x):
    return x%2!=0

res = filter(is_odd, list1)
print(list(res))


'''
or

list2 = [1,2,3,4,5]
res1 = filter(lambda x: x%2!=0,list2)
print(list(res1))
'''

#------------------------------------------------------------------------------------------------
#reduce

from functools import reduce
list3 = [1,2,3,4,5]

def add(a,b):
    return a+b
res = reduce(add, list3)
print(res)