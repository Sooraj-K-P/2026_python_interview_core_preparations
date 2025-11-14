def bubble_sort(lst):
    # Convert all items to integers (if they are strings)
    nums = [int(x) for x in lst]
    
    n = len(nums)
    for i in range(n):
        for j in range(0, n - i - 1):
            if nums[j] > nums[j + 1]:
                # Swap
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums

numbers = [2, 1, '4', 3, 6, 9, 8]
print(bubble_sort(numbers))

