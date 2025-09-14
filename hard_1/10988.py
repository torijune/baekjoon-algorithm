import sys
string = sys.stdin.readline().strip()

if string == string[::-1]:
    print(1)
else:
    print(0)