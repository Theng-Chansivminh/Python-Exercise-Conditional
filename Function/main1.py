# Without Functions
"""
temp1 = 77
celsius1 = (temp1 - 32) * 5 / 9
print(celsius1)

temp2 = 95
celsius2 = (temp2 - 32) * 5 / 9
print(celsius2)

temp3 = 50
celsius3 = (temp3 - 32) * 5 / 9
print(celsius3)
"""


# With function 1 - Reusable code
def fahrenheit_to_celsuis(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


print(fahrenheit_to_celsuis(66))
print(fahrenheit_to_celsuis(77))
print(fahrenheit_to_celsuis(94))


# Return Value
def get_greeting():
    return "Hello from a function."


message = get_greeting()
print(message)


# The pass statement is often used when developing,
# allowing you to define the structure first and implement details later
def my_function():
    pass


"""
A parameter is the variable listed inside the parentheses in the function definition.
An argument is the actual value that is sent to the function when it is called.
"""


# Arguments
def person(name, age, school):
    print(f"Hello {name}, I am {age} years old and I study at {school}")


# person("sivminh", 18, "RUPP") - First Method
person(name="sivminh", age=12, school="RUPP")  # - Second Method


# Parameters
def my_id(id):
    print("ID:", id)


my_id(1232)
