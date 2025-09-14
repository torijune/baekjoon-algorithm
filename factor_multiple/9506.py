import sys

while True:
    n = int(sys.stdin.readline())
    if n == -1:
        break
    
    factors = [i for i in range(1, n) if n % i == 0]
    
    if sum(factors) == n:
        print(f"{n} = {' + '.join(map(str, factors))}")
    else:
        print(f"{n} is NOT perfect.")