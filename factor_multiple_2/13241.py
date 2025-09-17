import sys

a,b = map(int, sys.stdin.readline().split())

a_factors = []
b_factors = []
muliples = []

for i in range(1, a+1):
    if a % i == 0:
        a_factors.append(i)

for i in range(1, b+1):
    if b % i == 0:
        b_factors.append(i)

for i in a_factors:
    for j in b_factors:
        if i * j % a == 0 and i * j % b == 0:
            muliples.append(i * j)

muliples.sort()

print(muliples[0])