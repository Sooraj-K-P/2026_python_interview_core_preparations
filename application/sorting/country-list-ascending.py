# Lists
countries = ["India", "Japan", "France", "USA", "Brazil"]
visits = [5, 2, 7, 4, 3]

# Bubble sort logic
n = len(visits)
for i in range(n):
    for j in range(0, n - i - 1):
        if visits[j] > visits[j + 1]:
            # Swap visits
            visits[j], visits[j + 1] = visits[j + 1], visits[j]
            # Swap corresponding countries to match
            countries[j], countries[j + 1] = countries[j + 1], countries[j]

# Print sorted results
print("Country visits sorted (ascending):")
for i in range(n):
    print(f"{countries[i]}: {visits[i]} visits")

# Most visited country
print(f"\nMost visited country: {countries[-1]} ({visits[-1]} visits)")
