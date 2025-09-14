import sys
n = int(sys.stdin.readline())
scores = list(map(int, sys.stdin.readline().split()))
max_score = max(scores)
new_scores = []
for score in scores:
    new_scores.append(score/max_score*100)
new_mean = sum(new_scores)/n
print(new_mean)