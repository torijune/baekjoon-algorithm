import sys
column, row = map(int, sys.stdin.readline().split())

matrix_1 = []
matrix_2 = []

for _ in range(column):
    matrix_1.append(list(map(int, sys.stdin.readline().split())))

for _ in range(column):
    matrix_2.append(list(map(int, sys.stdin.readline().split())))

for i in range(column):
    for j in range(row):
        print(matrix_1[i][j] + matrix_2[i][j], end=' ')
    print()