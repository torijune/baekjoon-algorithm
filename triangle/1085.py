import sys
x,y,w,h = map(int, sys.stdin.readline().split())

x_stick = min(x, w-x)
y_stick = min(y, h-y)

print(min(x_stick, y_stick))