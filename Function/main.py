"""
functions are block of reusable code that perform specific tasks
"""


# Resuable
def greet():
    print("I am ITE Student at RUPP")
    print("In the next future, I want to be an AI Engineer")


greet()


# Function Parameters
def greet(name):
    print(f"Hello", {name})


greet("Sivminh")


# Return Value
def add(a, b):
    return a + b


result = add(1, 6)
print(result)


# Default Parameters
def greet(name="Minh"):
    print(f"Hello", name)


greet("Yoo")


# Positional Arguments
def greet(name, message, age):
    print(f"Hello,{name}! {message} {age}")


# greet("Minh", "Welcome to Python")
# Keyword Argument
greet(name=" Sivminh", message="Welcome to Python!", age=12)
