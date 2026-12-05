import math
from collections import Counter

import Examples.D01 as ex
from get_data import get_input_data

raw_data = get_input_data(1)
# raw_data = ex.P1

ids = [int(x) for x in raw_data]
id_frequency = {}
for pid in ids:
    if pid in id_frequency:
        id_frequency[pid] += 1
    else:
        id_frequency[pid] = 1
sorted_ids = sorted(id_frequency.items(), key=lambda x: x[1])
top3_ids = [k for k, _ in sorted_ids[-3:]]
print(f"Part 1: {top3_ids} : {math.prod(top3_ids)}")
bottom3_ids = [k for k, _ in sorted_ids[:3]]
print(f"Part 2: {bottom3_ids} : {math.prod(bottom3_ids)}")


### Claude suggestion after my solution
counts = Counter(int(x) for x in raw_data)
top3 = [k for k, _ in counts.most_common(3)]
bottom3 = [k for k, _ in counts.most_common()[-3:]]
print(f"Claude: \nP1: {top3} : {math.prod(top3)}\nP2: {bottom3} : {math.prod(bottom3)}")
