import sys

target_weight = int(sys.stdin.readline())

min_bags = float('inf')

for kg_5 in range(target_weight // 5 + 1):
    remaining = target_weight - (kg_5 * 5)
    
    if remaining % 3 == 0:
        kg_3 = remaining // 3
        min_bags = min(min_bags, kg_5 + kg_3)

if min_bags == float('inf'):
    print(-1)
else:
    print(min_bags)