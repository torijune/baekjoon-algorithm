import sys

def lcm(a, b):
    def gcd(x, y):
        while y:
            x, y = y, x % y
        return x
    
    return a * b // gcd(a, b)

n = int(sys.stdin.readline())
for _ in range(n):
    a, b = map(int, sys.stdin.readline().split())
    print(f"Debug: a={a}, b={b}")  # 디버그 출력
    result = lcm(a, b)
    print(result)