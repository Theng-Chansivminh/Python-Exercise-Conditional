# Open file

"""
all below call mode
"r" => read
"w" => write
"a" => append
"bo" => binary mode ("rb","wb")
"""

lines = ["Fourth line\n", "Fifth line\n"]
file_object = open(file="test.txt", mode="a")
# file_object.write("Hello, World!\n")
# file_object.write("I love programming.")
file_object.writelines(lines)
