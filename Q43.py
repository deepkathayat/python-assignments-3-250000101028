# Q43: Find the index of a specified element in a list
lst = ["red", "green", "blue", "yellow"]
target = "blue"
if target in lst:
    print(f"Index of '{target}':", lst.index(target))
else:
    print(f"'{target}' not found.")
