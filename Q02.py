# Q02: Count the number of vowels in a given string
s = input("Enter a string: ")
count = sum(1 for ch in s.lower() if ch in "aeiou")
print("Number of vowels:", count)
