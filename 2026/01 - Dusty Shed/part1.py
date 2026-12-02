import sys
from collections import defaultdict

crates = defaultdict(int)

with open(sys.argv[1], "r") as f:

    for line in f:
        num = line.strip()
        crates[num] += 1

desc = {k: v for k, v in sorted(crates.items(), key=lambda item: item[1], reverse=True)}

product = 1
for x in list(desc)[0:3]:
    product *= int(x)
print(product)