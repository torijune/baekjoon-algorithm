import sys

n = int(sys.stdin.readline())

trees = []
for _ in range(n):
    trees.append(int(sys.stdin.readline()))

'''
1 3 "5" 7 "9" "11" 13 -> 3개
2 "4" 6 "8" "10" 12 "14" "16" 18 -> 5개

2,6 -> 2로 통일
2,6,6 -> 2로 통일
최소 공배수
'''

def gcd(x,y):
    while y:
        x,y = y, x%y
    return x

trees_diff = []
for i in range(1, len(trees)):
    trees_diff.append(trees[i] - trees[i-1])

common_divisor = trees_diff[0]
for i in range(1, len(trees_diff)):
    common_divisor = gcd(common_divisor, trees_diff[i])

print((trees[-1] - trees[0]) // common_divisor - len(trees) + 1)