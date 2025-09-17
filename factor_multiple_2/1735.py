import sys

a,b = map(int, sys.stdin.readline().split())
c,d = map(int, sys.stdin.readline().split())

if b != d:
    bottom = b*d
    top = a * d + c*b
else:
    bottom = b
    top = a + c

def gcd(x,y):
    while y:
        x,y = y, x%y
    return x

common_divisor = gcd(top,bottom)
top //= common_divisor
bottom //= common_divisor

print(top, bottom)