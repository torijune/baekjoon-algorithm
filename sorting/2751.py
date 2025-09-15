import sys

n = int(sys.stdin.readline())

numbers = []
for _ in range(n):
    number = int(sys.stdin.readline())
    numbers.append(number)

numbers = numbers.sort()
for number in set(numbers):
    print(number)