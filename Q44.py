# Q44: Copy one list into another and demonstrate difference between copy() and direct assignment
original = [1, 2, 3]
shallow_copy = original.copy()
direct_ref = original

original.append(4)

print("Original after append:", original)
print("Direct assignment (same object):", direct_ref)
print("Using copy() (independent copy):", shallow_copy)
