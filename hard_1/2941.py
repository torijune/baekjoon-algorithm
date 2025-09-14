import sys
raw_string = sys.stdin.readline().strip()

croatia_alphabet = ['c=', 'c-', 'dz=', 'd-', 'lj', 'nj', 's=', 'z=']

for i in range(len(croatia_alphabet)):
    if croatia_alphabet[i] in raw_string:
        raw_string = raw_string.replace(croatia_alphabet[i], 'a')

print(len(raw_string))