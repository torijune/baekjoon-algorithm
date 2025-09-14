import sys

M = int(sys.stdin.readline())
N = int(sys.stdin.readline())

def prime(n):
    if n ==1:
        return False
    for i in range(2, n):
        if n % i ==0:
            return False
    return True

primes = []
if M == N:
    if prime(M):
        print(M)
        print(M)
    else:
        print(-1)
else:
    for i in range(M, N+1):
        if prime(i):
            primes.append(i)

if len(primes) == 0:
    print(-1)
else:
    print(sum(primes))
    print(min(primes))