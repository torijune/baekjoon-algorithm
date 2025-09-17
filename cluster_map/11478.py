import sys

string = sys.stdin.readline().strip()

substring_set = set()
for i in range(len(string)):
    for j in range(i+1, len(string)+1):
        substring_set.add(string[i:j])

print(len(substring_set))