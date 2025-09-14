import sys
total = int(sys.stdin.readline())
n = int(sys.stdin.readline())
price = 0
for i in range(n):
    a,b = map(int, sys.stdin.readline().split())
    price += a*b
if price == total:
    print("Yes")
else:
    print("No")