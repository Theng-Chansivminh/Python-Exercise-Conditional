# Example 1: Writing and running a python script
# My first Python program
print("Hello, Python!")
print("Welcome to APL 1")


# Example 2: Variable and data types
name = "Sivminh"
age = 18
coffee_price = 2.99
is_student = True

print("Name ", name)
print("Age: ", age)
print("Coffee Price: ", coffee_price)
print("Student: ", is_student)
print(type(name))
print(type(age))
print(type(coffee_price))
print(type(is_student))

# Example 3: Collection data types
favorite_foods = ["Kuy Teav", "Fish Amok", "Bai Sach Chrouk"]
video_resolution = (1920, 1080)
student = {"name": "Dara", "age": 20}
interests = {"Gaming", "Music", "Coding"}
print(favorite_foods)
print(video_resolution)
print(student)
print(interests)

#  Example 4: User input and currency conversion
EXCHANGE_RATE = 4100  # Example exchange rate from USD to KHR
amount_usdd = float(input("Enter amount in USD: "))
amount_khr = amount_usdd * EXCHANGE_RATE

print(f"Total amount: {amount_khr:,.2f} KHR")

# Example 5: Convert video duration from seconds to minutes and seconds.
total_second = int(input("Enter video duration in second: "))
minutes = total_second // 60
seconds = total_second % 60
print(f"duration: {minutes} minutes and {seconds} seconds")

# Example 6: Convert hour to minutes and seconds
hour = int(input("Please enter your free hour: "))
minutes = hour * 60
seconds = minutes % 60
print(f"minutes: {minutes} and {seconds} seconds.")
