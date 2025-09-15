import sys

number = sys.stdin.readline().strip()

numbers = [int(num) for num in number]

numbers.sort(reverse=True)

for number in numbers:
    print(number, end='')
print()