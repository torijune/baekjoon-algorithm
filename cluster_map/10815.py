import sys

M = int(sys.stdin.readline())
M_numbers = set(map(int, sys.stdin.readline().split()))

N = int(sys.stdin.readline())
N_numbers = list(map(int, sys.stdin.readline().split()))

for number in N_numbers:
    if number in M_numbers:
        print(1, end=' ')
    else:
        print(0, end=' ')