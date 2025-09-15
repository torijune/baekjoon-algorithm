import sys

N, M = map(int, sys.stdin.readline().split())

board = []
result = []
for _ in range(N):
    board.append(sys.stdin.readline().strip())

for i in range(N-7):
    for j in range(M-7):
        black_fix_count = 0
        white_fix_count = 0

        for k in range(8):
            for l in range(8):
                if (k+l) % 2 == 0:
                    if board[i+k][j+l] != 'W':
                        white_fix_count += 1
                    else:
                        black_fix_count += 1
                else:
                    if board[i+k][j+l] != 'B':
                        white_fix_count += 1
                    else:
                        black_fix_count += 1

        result.append(black_fix_count)
        result.append(white_fix_count)

print(min(result))