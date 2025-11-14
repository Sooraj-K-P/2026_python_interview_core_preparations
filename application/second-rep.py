def second_repeating(nums):
    seen = []
    repeat = []

    for n in nums:
        if n in seen:
            if n not in repeat:
                repeat.append(n)
        else:
            seen.append(n)
    return repeat
nums = [4, 7, 5, 6, 8, 9,9, 9, 4,4, 7]
print(second_repeating(nums))  # Output: 6