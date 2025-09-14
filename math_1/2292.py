import sys
num = int(sys.stdin.readline())
box_num = 1
move = 1

while num > box_num:
    box_num += 6 * move
    move += 1

print(move)