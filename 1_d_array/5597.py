import sys
all_students = [i for i in range(1, 31)]
for _ in range(28):
    submitted = int(sys.stdin.readline())
    all_students.remove(submitted)

all_students.sort()
for student in all_students:
    print(student)