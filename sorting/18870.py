import sys

n = int(sys.stdin.readline())

numbers = list(map(int, sys.stdin.readline().split()))

sorted_numbers = sorted(set(numbers))
number_index = {}
for i, number in enumerate(sorted_numbers):
    number_index[number] = i

for number in numbers:
    print(number_index[number], end=' ')
print()