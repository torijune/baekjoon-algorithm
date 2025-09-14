import sys
string = sys.stdin.readline().strip()
string = string.upper()

alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
result = [0] * len(alphabet)

for i in range(len(alphabet)):
    if alphabet[i] in string:
        result[i] = string.count(alphabet[i])

max_index = result.index(max(result))
max_value = max(result)

if result.count(max_value) > 1:
    print('?')
else:
    print(alphabet[max_index])
