words = ["apple", "banana", "grapes", "kiwi"]

# Initialize vowel counters
vowel_count = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}

# Loop through each word and letter
for word in words:
    for ch in word.lower():
        if ch in vowel_count:
            vowel_count[ch] += 1

# Print the counts
for vowel, count in vowel_count.items():
    print(f"{vowel}: {count}")
