# Create a dictionary
my_dict = {"name": "Manasa", "age": 20}
print("Original dictionary:", my_dict)

# get()
print("Name:", my_dict.get("name"))
print("City:", my_dict.get("city", "Not found"))

# keys()
print("Keys:", my_dict.keys())

# values()
print("Values:", my_dict.values())

# update()
my_dict.update({"age": 21, "city": "Kolar"})
print("After update:",my_dict)

# setdefault()
my_dict.setdefault("course", "CS")
print("After setdefault:", my_dict)

# pop()
my_dict.pop("age")
print("After pop:", my_dict)

# popitem()
my_dict.popitem()
print("After popitem:", my_dict)

# copy()
new_dict = my_dict.copy()
print("Copied dictionary:", new_dict)

# clear()
my_dict.clear()
print("After clear:", my_dict)
