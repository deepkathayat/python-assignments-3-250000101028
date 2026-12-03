# Q04: Reverse a string without using built-in reverse functions
s = input("Enter a string: ")
rev = ""
for ch in s:
    rev = ch + rev
print("Reversed string:", rev)
