# Dictionary
# Key are uniqe and immutable, and value can be any type

# my_dicts = {key1: value1, key2: value2, ...}

# 1 - Example
# General
student = {"name": "Dara", "age": 18, "school": "RUPP"}


# 2 - Accesing values
print(student)
print(student["age"])

# 3 - Adding
student["Major"] = "ITE"
print(student)

# 4 - Updating items
student["age"] = 87
print(student)


# 5 - Removing items
del student["name"]
print(student)

# Essential Dictionary Methods

# Keys
keys = student.keys()
# print(keys)
print(student.keys())
# Values
print(student.values())
# Update
student.update({"age": 15, "Major": "CS"})
print(student)

# Clear
student.clear()
print(student)