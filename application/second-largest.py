def second_largest(nums):
    first = second = float('-inf')  # start with negative infinity
    
    for n in nums:
        if n > first:          # if current is bigger than first
            second = first     # update second
            first = n          # update first
        elif n > second and n != first:  
            second = n         # update second if n is between first and second
    return second

numbers = [1, 123212, 80, 21110, 90, 710, 451]
print("Second Largest:", second_largest(numbers))
