import sys

pattern = "rvbgyo"

s = ""

with open(sys.argv[1], "r") as f:

    for line in f:
        line = line.strip()
        s = ""
        for c in pattern:
            s += c * line.count(c)

moves = pos =0

line = s

pattern = "roygbv"

s = pattern * len(line)
for c in line:
    pos += 1
    moves += 1
    while c != s[pos]:
        moves += 1
        pos += 1
                
print(moves)