import sys

while True:
    a,b,c = map(int, sys.stdin.readline().split())

    if a == 0 and b == 0 and c == 0:
        break
    sides = sorted([a,b,c])
    if sides[2] >= sides[0] + sides[1]:
        print("Invalid")
        continue

    if a == b == c:
        print("Equilateral")
    elif a ==b or b ==c or a==c:
        print("Isosceles")
    else:
        print("Scalene")            
