# Q13: Check whether a given string starts and ends with a particular character
s = input("Enter a string: ")
ch = input("Enter the character: ")

print(f"Starts with '{ch}':", s.startswith(ch))
print(f"Ends with '{ch}':", s.endswith(ch))
