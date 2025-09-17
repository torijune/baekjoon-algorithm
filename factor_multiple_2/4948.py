import sys

def sieve_of_eratosthenes(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False
    
    return is_prime

while True:
    n = int(sys.stdin.readline())
    if n == 0:
        break
    
    # 2n까지의 소수를 미리 구하기
    is_prime = sieve_of_eratosthenes(2*n)
    
    count = 0
    for i in range(n+1, 2*n+1):
        if is_prime[i]:
            count += 1
    
    print(count)