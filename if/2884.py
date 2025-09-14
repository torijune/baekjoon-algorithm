import sys
h, m = map(int, sys.stdin.readline().split())

# 45분을 빼기
total_minutes = h * 60 + m - 45

# 음수가 되면 전날로
if total_minutes < 0:
    total_minutes += 24 * 60

h = total_minutes // 60
m = total_minutes % 60

print(h, m)