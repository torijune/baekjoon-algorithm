import sys
result = []
for i in range(10):
    numbers = int(sys.stdin.readline())
    rest = numbers % 42
    result.append(rest)
print(len(set(result)))