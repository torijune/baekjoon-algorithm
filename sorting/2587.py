import sys

numbers = []

for _ in range(5):
    number = int(sys.stdin.readline())
    numbers.append(number)

print(sum(numbers) // len(numbers))
print(numbers[(len(numbers) // 2)+1])