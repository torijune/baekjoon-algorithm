import sys
a,b,c = map(int, sys.stdin.readline().split())

if a == b == c:
    money = 10000 + a * 1000
elif  b != c and (a == b or a == c):
    money = 1000 + a * 100
else:
    money = max(a,b,c) * 100
print(money)