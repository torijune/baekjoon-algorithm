import sys

n,m = map(int, sys.stdin.readline().split())

n_numbers = list(map(int, sys.stdin.readline().split()))
m_numbers = list(map(int, sys.stdin.readline().split()))

n_set = set(n_numbers)
m_set = set(m_numbers)

print(len(n_set - m_set) + len(m_set - n_set))