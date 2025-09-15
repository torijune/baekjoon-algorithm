import sys

target = int(sys.stdin.readline())

for i in range(1, target):
    sum_digits = i
    temp = i
    while temp > 0:
        sum_digits += temp % 10
        temp //= 10
    
    if sum_digits == target:
        print(i)
        break
else:
    print(0)