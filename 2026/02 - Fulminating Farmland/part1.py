import sys

pattern = "roygbv"

moves = pos =0

with open(sys.argv[1], "r") as f:

    for line in f:
        line = line.strip()
        s = pattern * len(line)
        for c in line:
            pos += 1
            moves += 1
            while c != s[pos]:
                moves += 1
                pos += 1
                

print(moves)
