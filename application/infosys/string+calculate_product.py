# Extract all numbers from a string and calculate their product.

# text = "I have 3 apples and 5 bananas."


import re
from math import prod

def product_of_numbers(text: str) -> int:
    numbers = list(map(int, re.findall(r'\d+', text)))
    return prod(numbers) if numbers else 0

print(product_of_numbers("I have 3 apples and 5 bananas."))  # Output: 15

