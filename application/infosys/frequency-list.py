from collections import Counter

nums = [4, 7, 5, 6, 8, 9, 9, 9, 4, 5]
freq = Counter(nums)

print(freq)           # Counter({9: 3, 4: 2, 5: 2, 7: 1, 6: 1, 8: 1})
print(freq[9])        # Frequency of 9 → 3
