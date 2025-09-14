import sys
n = int(sys.stdin.readline())

for _ in range(n):
    money = int(float(sys.stdin.readline()))
    
    quarter = money // 25
    money -= 25 * quarter
    dime = money // 10
    money -= 10 * dime
    nickel = money // 5
    money -= 5 * nickel
    penny = money
    
    print(quarter, dime, nickel, penny)