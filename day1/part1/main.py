from collections import defaultdict
import heapq

f = open("input.txt")

id_count = defaultdict(int)

for line in f:
    id = int(line.strip())
    id_count[id] += 1

most_common_ids = []
for k, v in id_count.items():
    most_common_ids.append((-v, -k))

heapq.heapify(most_common_ids)

product = 1
for i in range(3):
    product *= -heapq.heappop(most_common_ids)[1]

print(product)