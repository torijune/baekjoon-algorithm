import sys

N, M = map(int, sys.stdin.readline().split())

N_words = []
for _ in range(N):
    N_words.append(sys.stdin.readline().strip())

M_words = []
for _ in range(M):
    M_words.append(sys.stdin.readline().strip())

count = 0
for word in M_words:
    if word in N_words:
        count += 1

print(count)