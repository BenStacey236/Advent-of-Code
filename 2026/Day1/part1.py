import heapq

from typing import List
from collections import Counter


INPUT_FILE: str = "Day1/input.txt"

ids: List[int] = []

with open(INPUT_FILE) as f:

    for line in f.readlines():

        ids.append(int(line))


frequencies: Counter = Counter(ids)

heap = []
for id, freq in frequencies.items():

    heapq.heappush(heap, (-freq, id))

result = 1
for i in range(3):
    freq, id = heapq.heappop(heap)

    print(f"The ({i + 1}) most common id is '{id}' with a frequency of '{-freq}'")

    result *= id

print(f"Result: {result}")

