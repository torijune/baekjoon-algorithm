import sys

n = int(sys.stdin.readline())
vals = []

for n in range(n):
    val = int(sys.stdin.readline())

while n >0:
    i, j = 0,1
    while j < n:
        if vals[i] > vals[j]:
            vals[i], vals[j] = vals[j], vals[i]
        i += 1
        j += 1
    n -= 1

for val in vals:
    print(val)