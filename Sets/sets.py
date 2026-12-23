# Sets

# my_sets={element1,element2,element3,...}

fruits = {"apple", "mango", "bananna"}

# print(type(fruits))

# Adding an elements
# fruit_add = fruits.add("JekJean")  # note that add() doesn’t return the updated set.
fruits.add("Mango")
print(fruits)

# Removing an elements
fruits.remove("bananna")
print(fruits)

# Sets Operations

# unions
set1 = {1, 2, 3}
set2 = {3, 4, 5}

print(set1.union(set2))

# intersaction
print(set1.intersection(set2))

# difference
print(set1.difference(set2))

# Syymetric_difference
print(set1.symmetric_difference(set2))
