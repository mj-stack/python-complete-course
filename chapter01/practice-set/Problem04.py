import os

# specify the directory path
path = "."

# list directory contents
files = os.listdir(path)

# print each item
for file in files:
    print(file)