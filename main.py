# Write a Python program to remove lines of a file starting with prefix
# - Coding and store the contents in a new file

file = open("demo.txt", "r")

file2 = open("demo2.txt", "a")

for line in file:
    if ("Coding") in line:
        file2.write(line)
file.close()
file2.close()