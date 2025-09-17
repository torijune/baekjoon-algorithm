import sys

M = int(sys.stdin.readline())
M_numbers = list(map(int, sys.stdin.readline().split()))

N = int(sys.stdin.readline())
N_numbers = list(map(int, sys.stdin.readline().split()))

# M_numbers에서 각 숫자의 개수를 세기
count_dict = {}
for num in M_numbers:
    count_dict[num] = count_dict.get(num, 0) + 1

for number in N_numbers:
    print(count_dict.get(number, 0), end=' ')