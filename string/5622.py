import sys
string = sys.stdin.readline().strip()
alphabet_number = {'ABC': 3, 'DEF': 4, 'GHI': 5, 'JKL': 6, 'MNO': 7, 'PQRS': 8, 'TUV': 9, 'WXYZ': 10}

total_time = 0

for i in string:
    for key, value in alphabet_number.items():
        if i in key:
            total_time += value

print(total_time)