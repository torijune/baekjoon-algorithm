import sys
n = int(sys.stdin.readline())
for _ in range(n):
    repeat, string = sys.stdin.readline().split()
    result = []
    for i in range(len(string)):
        result.append(string[i] * int(repeat))
    print(''.join(result))