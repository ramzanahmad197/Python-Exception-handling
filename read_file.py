# Reading a file with exception handling

import os

folder = os.path.dirname(os.path.abspath(__file__))


def read_file(name):
    path = os.path.join(folder, name)
    try:
        with open(path, "r") as f:
            data = f.read()
    except FileNotFoundError:
        print("Error: file", name, "not found")
    except PermissionError:
        print("Error: permission denied for", name)
    else:
        print("File", name, "read successfully")
        return data
    finally:
        print("Finished reading", name)


content = read_file("README.md")
if content:
    print(content)

print()
read_file("notes.txt")
