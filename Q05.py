# Q05: Check whether a given string is a palindrome
s = input("Enter a string: ")
cleaned = s.lower()
if cleaned == cleaned[::-1]:
    print(f"'{s}' is a Palindrome.")
else:
    print(f"'{s}' is NOT a Palindrome.")
