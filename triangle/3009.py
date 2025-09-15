import sys

point_1 = list(map(int, sys.stdin.readline().split()))
point_2 = list(map(int, sys.stdin.readline().split()))
point_3 = list(map(int, sys.stdin.readline().split()))
point_4 = []

x_1, y_1 = point_1
x_2, y_2 = point_2
x_3, y_3 = point_3

if x_1 == x_2:
    point_4.append(x_3)
elif x_1 == x_3:
    point_4.append(x_2)
else:
    point_4.append(x_1)

if y_1 == y_2:
    point_4.append(y_3)
elif y_1 == y_3:
    point_4.append(y_2)
else:
    point_4.append(y_1)

print(point_4[0], point_4[1])