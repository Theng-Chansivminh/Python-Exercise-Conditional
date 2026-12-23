# Python Lesson Notes

This README summarizes the Python topics and examples in this lesson folder.

## Lesson Files

| Folder | File | Topic |
|---|---|---|
| Conditional | [main.py](Conditional/main.py) | Welcome and general Python examples |
| Conditional | [arithmetic.py](Conditional/arithmetic.py) | Arithmetic operators |
| Conditional | [comparison_operator.py](Conditional/comparison_operator.py) | Comparison operators |
| Conditional | [logical_operator.py](Conditional/logical_operator.py) | Logical operators |
| Condition_Statements | [main.py](Condition_Statements/main.py) | `if`, `elif`, and `else` |
| Lists | [list.py](Lists/list.py) | Creating and modifying lists |
| Tuples | [tuple.py](Tuples/tuple.py) | Creating immutable tuples |
| Sets | [sets.py](Sets/sets.py) | Set operations |
| Dictionaries | [dict.py](Dictionaries/dict.py) | Key-value dictionaries |
| Loops | [for_loop.py](Loops/for_loop.py), [while_loop.py](Loops/while_loop.py), [break.py](Loops/break.py) | Repeating code |
| Function | [main.py](Function/main.py), [main1.py](Function/main1.py) | Reusable functions |
| Modules | [main.py](Modules/main.py) | Importing Python modules |
| Working with files | [main.py](Working%20with%20files/main.py) | Reading and writing files |

## Definitions

| Topic | Definition |
|---|---|
| Python | A high-level, general-purpose programming language that uses readable syntax. |
| Conditional statement | Code that runs only when a condition evaluates to `True`. |
| Arithmetic operator | A symbol that performs a mathematical calculation. |
| Comparison operator | A symbol that compares two values and returns `True` or `False`. |
| Logical operator | A symbol that combines or modifies Boolean conditions. |
| List | An ordered and changeable collection that allows duplicate values. |
| Tuple | An ordered collection that cannot be changed after creation. |
| Set | An unordered collection containing unique values. |
| Dictionary | A collection that stores values using unique keys. |
| Loop | A structure that repeats code while a condition is true or for each item. |
| Function | A reusable block of code that performs one specific task. |
| Parameter | A variable declared in a function definition. |
| Argument | An actual value passed to a function when it is called. |
| Module | A Python file containing reusable variables, functions, or classes. |
| File mode | A setting that determines whether a file is read, written, or appended to. |

## Conditional Statements

**Definition:** A conditional statement runs code only when a condition evaluates to `True`.

```python
age = 20

if age >= 18:
    print("You are an adult")
elif age >= 13:
    print("You are a teenager")
else:
    print("You are a child")
```

## Arithmetic Operators

**Definition:** Arithmetic operators perform mathematical calculations.

| Operator | Meaning | Example |
|---|---|---|
| `+` | Addition | `10 + 3` |
| `-` | Subtraction | `10 - 3` |
| `*` | Multiplication | `10 * 3` |
| `/` | Division | `10 / 3` |
| `%` | Remainder | `10 % 3` |
| `**` | Exponent | `10 ** 3` |
| `//` | Floor division | `10 // 3` |

```python
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)
print(a // b)
```

## Comparison Operators

**Definition:** Comparison operators compare values and return `True` or `False`.

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

```python
print(10 == 5)  # False
print(10 != 5)  # True
print(10 >= 10) # True
```

## Logical Operators

**Definition:** Logical operators combine or modify Boolean conditions.

| Operator | Meaning |
|---|---|
| `and` | True only if both conditions are true |
| `or` | True if at least one condition is true |
| `not` | Reverses a Boolean value |

```python
age = 20
has_ticket = True

print(age >= 18 and has_ticket)
print(age < 18 or has_ticket)
print(not has_ticket)
```

## Lists

**Definition:** A list is an ordered, changeable collection that can contain duplicate values and different types of data.

```python
fruits = ["Apple", "Mango", "Banana"]

fruits.append("Orange")
fruits.remove("Banana")

print(fruits)
print(fruits[0])
print(len(fruits))
```

## Tuples

**Definition:** A tuple is an ordered collection that cannot be changed after it is created.

```python
numbers = (1, 2, 3, 4)
fruits = ("Apple", "Mango")
single = (1,)

print(numbers)
print(fruits[0])
print(single)
```

## Sets

**Definition:** A set is an unordered collection that stores unique values.

```python
set1 = {1, 2, 3}
set2 = {3, 4, 5}

set1.add(6)
print(set1)
print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))
```

## Dictionaries

**Definition:** A dictionary stores data as key-value pairs, where each unique key identifies a value.

```python
student = {
    "name": "Dara",
    "age": 18,
    "school": "RUPP"
}

print(student["name"])
student["major"] = "ITE"
student["age"] = 19

print(student.keys())
print(student.values())
```

## Loops

**Definition:** A loop repeats a block of code for each item or while a condition remains true.

### For Loop

**Definition:** A `for` loop iterates over items in a sequence or over a range of numbers.

```python
for fruit in ["Apple", "Mango", "Banana"]:
    print(fruit)

for number in range(5):
    print(number)
```

### While Loop

**Definition:** A `while` loop repeats while its condition is true.

```python
count = 0

while count < 5:
    print(count)
    count += 1
```

### Break and Continue

**Definition:** `break` stops a loop and `continue` skips the rest of the current iteration.

```python
for number in range(5):
    if number == 3:
        break
    print(number)

for number in range(5):
    if number == 2:
        continue
    print(number)
```

## Functions

**Definition:** A function is reusable code that performs a specific task.

```python
def greet(name="Student"):
    return "Hello, " + name


print(greet())
print(greet("Sivminh"))
```

A parameter is a variable in the function definition. An argument is the actual value passed to the function.

```python
def add(a, b):
    return a + b


result = add(10, 5)
print(result)
```

## Modules

**Definition:** A module is a Python file containing reusable variables, functions, or classes that can be imported into another Python file.

```python
import math

print(math.sqrt(16))
print(math.factorial(5))
```

```python
from math import sqrt, pi

print(sqrt(25))
print(pi)
```

## Working with Files

**Definition:** Working with files means using Python to open, read, write, append, or manage file data.

| Mode | Meaning |
|---|---|
| `"r"` | Read |
| `"w"` | Write and replace existing content |
| `"a"` | Append |
| `"rb"` | Read in binary mode |
| `"wb"` | Write in binary mode |

```python
with open("test.txt", "a") as file_object:
    file_object.write("Hello, World!\n")
    file_object.writelines(["Fourth line\n", "Fifth line\n"])
```

Using `with` automatically closes the file after the block finishes.

## Run the Examples

From the `Coding/Lesson` folder:

```bash
python3 Conditional/main.py
python3 Conditional/arithmetic.py
python3 Conditional/comparison_operator.py
python3 Conditional/logical_operator.py
python3 Condition_Statements/main.py
python3 Lists/list.py
python3 Tuples/tuple.py
python3 Sets/sets.py
python3 Dictionaries/dict.py
python3 Loops/for_loop.py
python3 Loops/while_loop.py
python3 Loops/break.py
python3 Function/main.py
python3 Function/main1.py
python3 Modules/main.py
python3 "Working with files/main.py"
```