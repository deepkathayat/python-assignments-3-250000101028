# Q38: Remove duplicate elements from a list
lst = [1, 2, 2, 3, 4, 4, 5, 1]
unique_lst = []
for item in lst:
    if item not in unique_lst:
        unique_lst.append(item)

print("Original list:", lst)
print("Without duplicates:", unique_lst)
