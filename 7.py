#dictionaries 
#Key Value pairs

birthday = {
    "bhumi": "26-01-2000",
    "ammu" : "04-10-2007",
    "mom": "08-08-1976"
}

print(birthday)
print()
print(birthday.get("papa" , "not found"))
print(birthday)
print()

print("adding new person to list: ")
birthday["ankith"] = "14-07-2000"
birthday["bhumi"] = "20-01-2000"

print(birthday)

print(birthday.keys())
print(birthday.values())
print(birthday.items())


#adding dict to another dict

print("adding new dictionary to existing dictionary: ")
fav_color = {
    "bhu" : "pink",
    "ank" : " blue"
}

birthday.update(fav_color)
print(birthday)




item1 = {
    "product" : "milk",
    "weight" : 2,
    "price" : 100
}

item2 = {
    "product" : "sugar",
    "weight" : 4,
    "price" : 999.90
}
item3 = {
    "product" : "coffee",
    "weight" : 6,
    "price" : 890
}


items = [item1,item2,item3,]
print(f"Total weight: {item1["weight"]+ item2["weight"]+ item3["weight"]} Kg")
