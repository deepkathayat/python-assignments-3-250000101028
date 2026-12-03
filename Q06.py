# Q06: Count uppercase and lowercase characters in a string
s = input("Enter a string: ")
upper = sum(1 for ch in s if ch.isupper())
lower = sum(1 for ch in s if ch.islower())

print("Uppercase characters:", upper)
print("Lowercase characters:", lower)
