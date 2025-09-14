import sys

n = int(sys.stdin.readline())
numbers = list(map(int, sys.stdin.readline().split()))

def prime(n):
    if n ==1:
        return False
    for i in range(2, n):
        if n % i ==0:
            return False
    return True

count = 0
for number in numbers:
    if prime(number):
        count += 1

print(count)