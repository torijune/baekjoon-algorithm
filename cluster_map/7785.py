import sys

n = int(sys.stdin.readline())

in_name = set()
for _ in range(n):
    name, action = sys.stdin.readline().split()
    if action == "enter":
        in_name.add(name)
    else:
        in_name.discard(name)

for name in sorted(in_name, reverse=True):
    print(name)