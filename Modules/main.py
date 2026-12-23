"""
A Python module is a file containing reusable
code, such as functions.
"""

# Import the whole module and access functions with math.function_name.
import math

print("Floor of 5.7:", math.floor(5.7))

# Import selected functions directly.
# The `as` keyword gives factorial a shorter alias: fact.
from math import factorial as fact
from math import sqrt

print("Square root of 16:", sqrt(16))
print("Factorial of 5:", fact(5))

# Avoid wildcard imports: they bring many names into this file,
# making it less clear where each name comes from.
# from math import *
from math import *

print(sqrt(25))  # Output: 5.0
print(pi)  # Output: 3.141592653589793
