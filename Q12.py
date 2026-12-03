# Q12: Find the first and last occurrence of a character using string methods
s = input("Enter a string: ")
ch = input("Enter character to search: ")

first = s.find(ch)
last = s.rfind(ch)

if first != -1:
    print(f"First occurrence index: {first}")
    print(f"Last occurrence index: {last}")
else:
    print(f"'{ch}' not found in the string.")
