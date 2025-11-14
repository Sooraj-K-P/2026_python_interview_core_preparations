def smallest(s):
    smallest = s[0]
    for n in s:
        if n < smallest:
            smallest = n
    return smallest

inputs = [3, 4, -1, 1]
smallest_value = smallest(inputs)
print("Smallest value:", smallest_value)

# Find index of that smallest value
index_of_smallest = inputs.index(smallest_value)
print("Index of smallest value:", index_of_smallest)