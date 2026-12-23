# Tuples
# A tuple is an ordered collection of values.
# It can hold different types of values, and it is immutable:
# its items cannot be changed after the tuple is created.
numbers = (1, 2, 3, 4, 5)
fruits = ("Apple", "Banana", "Mango")
mixed_tuple = (1, "Apple", 3.14, True)
single_element_tuple = (1,)  # Note Comma
empty_tuple = ()

print("Numbers:", numbers)
print("Fruits:", fruits)
print("Mixed tuple:", mixed_tuple)
print("Single-element tuple:", single_element_tuple)
print("Empty tuple:", empty_tuple)
print("Single-element tuple type:", type(single_element_tuple))

# Tuples are immutable, but they can be indexed.
print("First fruit:", fruits[0])

# Tuples can be combined using +.
another_fruit = ("Mango",)
my_fruit_tuple = fruits + another_fruit
print("Combined tuple:", my_fruit_tuple)

name = ("John", "Dara", "Seyha")
# friend = "We are best friends: " + ", ".join(name)
friend = ("We are best friends: ",) + name
print(friend)
