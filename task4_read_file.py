# Task 4: Read from a File
# Opens sample.txt in read mode and displays its contents using file.read().

filename = "sample.txt"

file = open(filename, "r")
content = file.read()
file.close()

print(f"Contents of {filename}:")
print("-" * 40)
print(content, end="")
print("-" * 40)
