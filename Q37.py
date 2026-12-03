# Q37: Find the second-largest element in a list
lst = [12, 45, 2, 41, 31, 10, 45]
unique_sorted = sorted(set(lst))
if len(unique_sorted) >= 2:
    print("Second-largest element:", unique_sorted[-2])
else:
    print("List does not have a second-largest element.")
