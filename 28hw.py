from functools import reduce

cart = [
    {"name":"laptop","price":8000, "quantity":1},
    {"name":"Mouse","price":500, "quantity":2},
    {"name":"Keyboard","price":788000, "quantity":1},
    {"name":"Monitor","price":89000, "quantity":3},
]

total_cost = list(map(lambda item: item["quantity"]*item["price"], cart))
costly_items = list(filter(lambda cost: cost>100000, total_cost))
overall_cost = reduce(lambda x,y:x+y, costly_items)

print(total_cost)
print(costly_items)
print(overall_cost)