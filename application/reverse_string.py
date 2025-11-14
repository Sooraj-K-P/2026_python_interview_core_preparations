def reversed_list(s):
    showing = []              # start with empty list
    for item in s:
        showing = [item] + showing   # prepend each item
    return showing

# Test it
nums = [1, 2, 3, 4, 5]
print("Original:", nums)
print("Reversed:", reversed_list(nums))
