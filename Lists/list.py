# Lists
# my_list=[]
my_list = ["Sivminh", 1, "Apple", 3.14]
my_list2 = [1, 213, 96, 5]

# my_list[0:1]=["Dara"]
# print(my_list)

# Add and sort list values.
my_list.append("Mango")
my_list2.sort()

print(my_list)
print(my_list2)

# Length, index, remove
length = len(my_list2)
index = my_list.index("Apple")

print(length)
print(index)

my_list.remove("Mango")
print(my_list)


# Slice lists.
print("First 3 items:", my_list[0:3])
print("All except the last item:", my_list2[:-1])
