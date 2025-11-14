def largest(s):
    largest = s[0]

    for n in s:
        if n < largest:
            largest = n 
    return largest

input_list = [10, 20, 5, 40, 25]
print(largest(input_list))  