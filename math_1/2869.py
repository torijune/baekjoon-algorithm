import sys

a, b, v = map(int, sys.stdin.readline().split())

# 마지막 날에는 미끄러지지 않으므로 (v-a)까지 올라가면 됨
if v <= a:
    print(1)
else:
    # (v-a)까지 올라가는데 걸리는 일수
    remaining = v - a
    days = (remaining + (a - b) - 1) // (a - b)  # 올림 계산
    print(days + 1)  # 마지막 날 추가