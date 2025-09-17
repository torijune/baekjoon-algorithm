import sys

m,n = map(int, sys.stdin.readline().split())

m_names = []
for _ in range(m):
    m_names.append(sys.stdin.readline().strip())

n_names = []
for _ in range(n):
    n_names.append(sys.stdin.readline().strip())

zz = set(m_names) & set(n_names)

print(len(zz))
for name in sorted(zz):
    print(name)