# Task 3: Write to a File
# Creates a text file named sample.txt and writes content to it using open() and write().

filename = "sample.txt"
content = (
    "Hello, Python!\n"
    "This file was created using open() and write().\n"
    "Python & Bash Assignment - Divyansh Chauhan\n"
)

file = open(filename, "w")
file.write(content)
file.close()

print(f"Successfully wrote content to {filename}.")
