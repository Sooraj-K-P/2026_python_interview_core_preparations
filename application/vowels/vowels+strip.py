chars = ['h', 'e', 'l', 'l', 'o', ' H', 'A', 'I']

vowels = [ch.strip().lower() for ch in chars if ch.strip().lower() in 'aeiou']
print(vowels)
