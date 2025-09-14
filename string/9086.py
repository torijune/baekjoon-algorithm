import sys
n = int(sys.stdin.readline())
for _ in range(n):
    string = sys.stdin.readline().strip()
    first = string[0]
    last = string[-1]
    print(first+last)