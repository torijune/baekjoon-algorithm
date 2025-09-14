import sys
a,b = map(str, sys.stdin.readline().split())
a_reverse = a[::-1]
b_reverse = b[::-1]
if int(a_reverse) > int(b_reverse):
    print(a_reverse)
else:
    print(b_reverse)