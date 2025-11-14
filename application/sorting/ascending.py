
numbers = [12, 4, 56, 1, 89, 34, 23]

n = len(numbers)
for i in range (n):
    for j in range (0, n - i - 1):
        if numbers [j] > numbers[j+1]:
            numbers[j] , numbers[j+1] = numbers[j+1] , numbers[j]

print("List in ascending order:", numbers)