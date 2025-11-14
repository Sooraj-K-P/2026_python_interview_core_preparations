
# input
# [1,2,[1,2,3],(4,5),6]

# output
# [1,2,1,2,3,4,5,6]


def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, (list, tuple)):
            result.extend(item)  # add elements of list or tuple
        else:
            result.append(item)
    return result

# Example
data = [1, 2, [1, 2, 3], (4, 5), 6]
flattened = flatten(data)
print(flattened)
