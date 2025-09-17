import sys

n = int(sys.stdin.readline())


def is_prime(num):
    if num == 0 or num == 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

for _ in range(n):
    num = int(sys.stdin.readline())

    while True:
        if is_prime(num):
            print(num)
            break
        else:
            num += 1