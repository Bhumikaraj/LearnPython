cities = {
    "bangalore" : "mudde",
    "mysore" : "pak",
    "dharwad" : "peda",
    "mangalore" :"ice",
    "hubli" : "chakli"
}

print(cities)

#adding new city
cities["shivmoga"] = "kadbu"
print("added new city: ", cities)
#update dish

cities["bangalore"] = "palav"
print("updated a city: ", cities)

#remove a city
del cities["mysore"]
print("removed a city: ", cities)

print(cities.keys())
print(cities.values())


#nested dict
d={
    "friend1" :{
    "name":"ank",
    "food": "burger",
    "sub": "SCM"
},
"friend2" :{
    "name":"ammu",
    "food": "pizza",
    "sub": "CS"
}
}
print(d["friend1"]["food"])