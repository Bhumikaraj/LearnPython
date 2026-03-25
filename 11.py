#https://github.com/chandansgowda/learn-python-in-kannada/blob/main/notes/11.md

l = [1,22,34,42]
total = 0

for num in l:
    print(total)
    total = total + num
print("final sum is: ",total)


k = [1,44,66,77,2,4]
double = []
for num in k:
    double.append(num*2)
    print(double)
print("final list is: " , double)

foods = ["idly", "vade", "dose", "karabath"]

for food in foods:
    print(f"I like {food}")



student_marks = {"bhumi":85, 
         "ammu": 24,
         "lathaa": 50}

for student,marks in student_marks.items():
    print(f"{student} has {marks} marks")
    
    
    
stud1 = ["ankith", "bhumi", "catu0", "dolly"]
marks1 = [12,33,55,566]

stud_marks = {}

for i in range(len(stud1)):
    stud_marks[stud1[i]] = marks1[i]
print(stud_marks)

#otherway
stud3 = ["ankith", "bhumi", "catu0", "dolly"]
marks3 = [12,33,55,66]

st_marks = {}

for i in range(4):  #can also give like(start,stop,skip)
    st_marks[stud3[i]] = marks3[i]
print(st_marks)


#other way
stud2 = ["ankith", "bhumi", "cat", "dolly"]
marks2 = [1,3,5,6]

stude_marks = {}
for index, student in enumerate(stud2):
    stude_marks[student] = marks2[index]
    
print(stude_marks)


#listcomprehension
#squares
new_list = [1,22,33,44]
sq = [num*2 for num in new_list]
print(sq)



#cubes
cubes = [x for x in range(1,11)]
print(cubes)

cl = [x**3 for x in cubes]
print(cl)



#cities

city = ["mandya", "mysore", "blore"]
upper_city = [x.upper() for x in city]
print(upper_city)



#dictionary

numbers = [1,2,3,4,5]
sqaures_dict = {num:num**2 for num in numbers}
print(sqaures_dict)



#if condition in this
#cubes
cubes = [x for x in range(1,11)]
print(cubes)

cl = [x**3 for x in cubes if x%3 == 0]
print(cl)
 
 
#names lenghth
names = ["anand","pooja","nikhil"]
name_lenghts = {name: len(name) for name in names}
print(name_lenghts)



#citypopulation

city_population = {
    "Bengaluru": 84,
    "Mysuru": 11,
    "Hubballi": 9,
    "Mangaluru": 5
}
#of the form key= city and value= 84,11 etc
#so EXPRESSION city, population in LIST.items() if CONDITION
large_cities = {city: population for city, population in city_population.items() if population >10}
print(large_cities)


list = "This-is-Bhumika"
l = list.split("-")
print(l)