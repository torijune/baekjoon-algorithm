import sys
a,b,c = map(int, sys.stdin.readline().split())

sides = sorted([a,b,c])

while sides[2] >= sides[0] + sides[1]:
    sides[2] -= 1

print(sum(sides))