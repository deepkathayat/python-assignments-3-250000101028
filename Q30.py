# Q30: Count the number of even and odd elements in a list
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_count = sum(1 for x in lst if x % 2 == 0)
odd_count = len(lst) - even_count

print("List:", lst)
print("Even count:", even_count)
print("Odd count:", odd_count)
