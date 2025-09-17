import sys

def sieve_of_eratosthenes(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False
    
    return is_prime

n = int(sys.stdin.readline())

for _ in range(n):
    num = int(sys.stdin.readline())
    
    # num까지의 소수를 미리 구하기
    is_prime = sieve_of_eratosthenes(num)
    
    count = 0
    for i in range(2, num // 2 + 1):
        if is_prime[i] and is_prime[num - i]:
            count += 1
    
    print(count)