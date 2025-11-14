A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8, 9],
    [1, 2, 3]
]

# Add element-wise
result = [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

for row in result:
    print(row)
