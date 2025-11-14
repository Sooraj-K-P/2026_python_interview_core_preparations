def find_largest(nums): 
    largest = nums[0]
    for n in nums:
        if n > largest:
            largest = n
    return largest

numbers = [1, 123212, 80, 21110, 90, 710, 451]
print(find_largest(numbers)) 