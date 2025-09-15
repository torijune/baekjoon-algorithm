import sys

N,M = map(int, sys.stdin.readline().split())
cards = list(map(int, sys.stdin.readline().split()))

sum = 0

for i in range(N):
    for j in range(i+1, N):
        for k in range(j+1,N):
            if cards[i] + cards[j] + cards[k] > M:
                continue
            else:
                sum = max(sum, cards[i] + cards[j] + cards[k])

print(sum)