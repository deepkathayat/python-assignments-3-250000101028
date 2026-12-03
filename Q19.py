# Q19: Count the frequency of each character in a string
s = input("Enter a string: ")
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print("Character frequencies:")
for ch, count in freq.items():
    print(f"  '{ch}': {count}")
