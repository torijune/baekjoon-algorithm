import sys
n = int(sys.stdin.readline())

'''
a1 = 1 + 1 + 2
a2 = 1(맨위) + 1(추가 위) + 2(밑면) + 1 * 2(옆면)
an = 1 + n -1 + n + 2n
an = 4n 
'''

print(4*n)