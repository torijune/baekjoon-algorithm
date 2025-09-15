import sys

n,m = map(int, sys.stdin.readline().split())

scores = list(map(int, sys.stdin.readline().split()))

scores.sort(reverse=True)

print(scores[m-1])