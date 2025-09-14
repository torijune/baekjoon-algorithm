import sys
columns, rows = 9,9

matrix = []

for _ in range(columns):
    for _ in range(rows):
        matrix.append(list(map(int, sys.stdin.readline().split())))

    max_value = 0
    for i in range(columns):
        for j in range(rows):
            if matrix[i][j] > max_value:
                max_value = matrix[i][j]
                max_value_index = (i, j)

print(max_value)
print(max_value_index[0] + 1, max_value_index[1] + 1)