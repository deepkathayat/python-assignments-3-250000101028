# Q49: Demonstrate tuple immutability and create a modified tuple using concatenation
tup = (10, 20, 30, 40)
print("Original tuple:", tup)

# Trying tup[1] = 25 would raise TypeError: 'tuple' object does not support item assignment
try:
    tup[1] = 25
except TypeError as e:
    print("Immutability demonstrated -> Error:", e)

# Creating a modified tuple via concatenation
modified_tup = tup[:1] + (25,) + tup[2:]
print("Modified tuple:", modified_tup)
