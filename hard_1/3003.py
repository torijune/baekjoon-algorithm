import sys
numbers = list(map(int, sys.stdin.readline().split()))
list = [1, 1, 2, 2, 2, 8]

result = []

for i in range(len(numbers)):
    if numbers[i] != list[i]:
        result.append(list[i] - numbers[i])
    else:
        result.append(0)
print(*result)