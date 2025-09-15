import sys
n = int(sys.stdin.readline())

x_list = []
y_list = []

for _ in range(n):
    x,y = map(int, sys.stdin.readline().split())
    x_list.append(x)
    y_list.append(y)

x_min = min(x_list)
x_max = max(x_list)
x_length = x_max - x_min
y_min = min(y_list)
y_max = max(y_list)
y_length = y_max - y_min

print(x_length * y_length)