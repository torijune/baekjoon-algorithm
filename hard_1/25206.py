import sys
n = 20
total_score = 0
total_level = 0
for _ in range(n):
    subject, level, grade = sys.stdin.readline().split()
    total_level += level
    if grade == 'A+':
        total_score += 4.5 * level
    elif grade == 'A0':
        total_score += 4.0 * level
    elif grade == 'B+':
        total_score += 3.5 * level
    elif grade == 'B0':
        total_score += 3.0 * level
    elif grade == 'C+':
        total_score += 2.5 * level
    elif grade == 'C0':
        total_score += 2.0 * level
    elif grade == 'D+':
        total_score += 1.5 * level
    elif grade == 'D0':
        total_score += 1.0 * level
    elif grade == 'F':
        total_score += 0.0 * level
    elif grade == 'P':
        continue

print(total_score / total_level)