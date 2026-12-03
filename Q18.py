# Q18: Find the longest word in a given sentence using string operations
sentence = input("Enter a sentence: ")
words = sentence.split()
if words:
    longest = max(words, key=len)
    print(f"Longest word: '{longest}' (Length: {len(longest)})")
else:
    print("No words entered.")
