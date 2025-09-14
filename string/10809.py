import sys
string = sys.stdin.readline().strip()
# string['a'].index()
result = [-1] * 26
alphabet = 'abcdefghijklmnopqrstuvwxyz'
# alphapet['0'] = a
for i in range(len(alphabet)):
    if alphabet[i] in string:
        result[i] = string.index(alphabet[i])
print(*result)